import sys, os, importlib, inspect, yaml, time, json, cv2
import numpy as np
from test_gen_code import get_embodiment_config
from vlm_verifier import VLMVerifier

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)


SCRIPT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "script")
CONFIGS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "task_config")
OBJECTS_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets/objects")


def create_task_config(task_config_path, task_name):
    """
    Create a new task config file from the template if it doesn't exist.

    Args:
        task_config_path (str): Path to the target config file.
        task_name (str): Name of the task.
    """
    print(f'Create task config from {os.path.join(SCRIPT_PATH, "_task_config_template.json")}')
    with open(os.path.join(SCRIPT_PATH, "_task_config_template.json"), "r") as file:
        task_config_template = json.load(file)
    task_config_template["task_name"] = task_name
    with open(task_config_path, "w") as f:
        yaml.dump(task_config_template, f, default_flow_style=False, sort_keys=False)


class ChainExecutor:
    def __init__(self, headless=True, enable_verification=False):
        self.headless = headless
        self.env = None
        self.loaded_classes = {} # 缓存类: {'place_mouse_pad': ClassObj}
        self.config = {}
        
        try:
            self.verifier = VLMVerifier() 
            self.enable_verification = enable_verification
            print(">>> [ChainExecutor] VLM Verification ENABLED.")
        except Exception as e:
            print(f">>> [ChainExecutor] Warning: VLM init failed ({e}). Verification DISABLED.")
            self.verifier = None
            self.enable_verification = False
        
    def _load_task_class(self, task_name):
        if task_name in self.loaded_classes:
            return self.loaded_classes[task_name]
            
        module_path = f"envs.{task_name}"
        try:
            module = importlib.import_module(module_path)
            for name, obj in inspect.getmembers(module, inspect.isclass):
                # 排除 Base_Task，寻找具体的任务类
                if hasattr(obj, 'load_actors') and hasattr(obj, 'play_once') and name != 'Base_Task':
                    self.loaded_classes[task_name] = obj
                    return obj
        except Exception as e:
            print(f"Error loading {task_name}: {e}")
        return None

    def _get_config(self, task_name, group_name=None):
        """生成任务配置"""
        task_config_path = os.path.join(root_dir, "task_config", f"{task_name}.yml")
        if not os.path.isfile(task_config_path):
            create_task_config(task_config_path, task_name)
            print(f"Task config file is missing, please check {task_config_path}")

        
        embodiment_config_path = os.path.join(root_dir, "task_config", "_embodiment_config.yml")
        
        # 1. 读取基础配置
        if os.path.exists(task_config_path):
            with open(task_config_path, "r", encoding="utf-8") as f:
                args = yaml.load(f.read(), Loader=yaml.FullLoader)
        else:
            args = {"embodiment": ["aloha"]} # 默认值

        # 2. 补全 Randomization (防止崩)
        args["domain_randomization"] = {
            "random_background": True, "cluttered_table": False, 
            "clean_background_rate": 0.02, "random_head_camera_dis": 0,
            "random_table_height": 0.0, "random_light": False,
            "crazy_random_light_rate": 0.0, "random_embodiment": False,
        }

        # 3. 解析机器人配置
        with open(embodiment_config_path, "r", encoding="utf-8") as f:
            emb_types = yaml.load(f.read(), Loader=yaml.FullLoader)
        
        e_type_list = args.get("embodiment")
        
        def get_file(et): return os.path.join(root_dir, emb_types[et]["file_path"])
        
        if len(e_type_list) == 1:
            args["left_robot_file"] = get_file(e_type_list[0])
            args["right_robot_file"] = get_file(e_type_list[0])
            args["dual_arm_embodied"] = True
        
        # 加载机器人具体参数
        args["left_embodiment_config"] = get_embodiment_config(args["left_robot_file"])
        args["right_embodiment_config"] = get_embodiment_config(args["right_robot_file"])
        
        args["task_name"] = task_name
        base_save_path = os.path.join(root_dir, "data", "chain_data")
        
        if group_name:
            # 如果指定了名字，就存到 data/chain_data/group_name/ 下
            args["save_path"] = os.path.join(base_save_path, group_name)
        else:
            args["save_path"] = os.path.join(base_save_path, "DefaultTask")

        # 关键：开启数据保存，但关闭窗口渲染
        args["save_data"] = True 
        args["render_freq"] = 0 if self.headless else 10
        
        return args


    def setup_super_scene(self, task_list, group_name=None, episode_id=0):
        """初始化环境，并加载列表里所有任务的物体"""
        if not task_list:
            return False

        first_task = task_list[0]
        FirstClass = self._load_task_class(first_task)
        
        if not FirstClass:
            print(f"!!! Fatal: Could not load first task {first_task}")
            return False

        print(f"\n>>> [Init] Creating World base on {first_task} (Episode {episode_id})...")

        try:
            self.env = FirstClass()
            
            config = self._get_config(first_task, group_name=group_name)
            config["now_ep_num"] = episode_id
            config["seed"] = episode_id
            
            self.env.setup_demo(**config)
            
        except Exception as e:
            # 如果是 UnStableError (物体爆炸) 或其他初始化错误
            print(f"⚠️  Scene Initialization Failed (Seed {episode_id}): {e}")
            print("   -> Skipping this episode due to physics instability.")
            
            # 必须关闭环境以清理显存，否则下次也会挂
            if self.env:
                try:
                    self.env.close()
                except:
                    pass
                self.env = None
                
            return False  # 告诉调用者：这次初始化失败了
        
        # 2. 注入后续任务的所有物体
        # 注意：从第二个任务开始遍历
        for t_name in task_list[1:]:
            # 在加载下一个任务前，先锁定当前桌面的物体位置
            self._update_occupancy_grid()

            print(f">>> [Inject] Loading actors for {t_name}...")
            TClass = self._load_task_class(t_name)
            if TClass:
                try:
                    # 这一步把物体加到 self.env 里, 要求 Task 的 load_actors 必须具备“避障能力”
                    TClass.load_actors(self.env)
                except Exception as e:
                    print(f"Warning: Failed to inject actors for {t_name}: {e}")
        
        return True


    def _update_occupancy_grid(self):
        """
        场景感知 Context-Aware Instantiation
        扫描当前场景中所有 Actor, 将它们的位置标记为禁止区域 (Prohibited Area)。
        这样下一个任务加载物体时，就会避开这些区域。
        """
        if not self.env:
            return

        # 获取场景中所有的物体 (过滤掉地面、墙壁、桌子等静态物体)
        # 注意：你需要根据你的物体命名规则来过滤
        ignored_actors = ["ground", "wall", "table", "room_table"]
        
        for actor in self.env.scene.get_all_actors():
            name = actor.get_name()
            if name in ignored_actors:
                continue
                
            # 调用 env 自带的 add_prohibit_area 方法
            # 这会在 self.env.prohibited_area 列表中添加 [x_min, y_min, x_max, y_max]
            # padding=0.05 表示在物体周围多留 5cm 的安全距离
            self.env.add_prohibit_area(actor, padding=0.05)
            
        print(f"   🛡️ Context-Aware: Updated prohibited areas. Count: {len(self.env.prohibited_area)}")


    def run_sequence(self, task_list):
        """
        依次执行任务列表
        """
        if not self.env:
            print("Error: Environment not setup. Call setup_super_scene first.")
            return

        all_tasks_passed = True
        
        # Define where verification images should go
        debug_image_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../data/debug_images")

        for i, task_name in enumerate(task_list):
            print(f"\n>>> [Task {i+1}/{len(task_list)}] Executing: {task_name}")
            
            TaskClass = self._load_task_class(task_name)
            
            # execute play_once
            try:
                if i == 0:
                    self.env.play_once()
                else:
                    TaskClass.play_once(self.env)
                print(f"    -> Success: {task_name}")
            except Exception as e:
                print(f"    -> Failed: {task_name} | Error: {e}")
                import traceback
                traceback.print_exc() # 打印完整报错堆栈
                print(f"!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!\n")
                
                all_tasks_passed = False
                break 
            
            # VLM Verification using save_camera_images
            # after task finish play_once()
            if self.enable_verification and self.verifier:
                print(f"    -> 📸 Capturing state for verification...")
                
                # A. Call the environment's method
                # We use a unique ID for the folder so images don't get overwritten
                generate_id = f"episode_{getattr(self.env, 'ep_num', 0)}"
                step_label = f"step{i}_verify"
                
                self.env.save_camera_images(
                    task_name=task_name,
                    step_name=step_label,
                    generate_num_id=generate_id,
                    save_dir=debug_image_dir
                )
                
                # B. Reconstruct the path to pass to VLM
                # Logic must match save_camera_images: save_dir/task_name/generate_id/filename.png
                # Filename logic: episode{ep_num}_{step_num}_{step_desc}.png
                ep_num = getattr(self.env, 'ep_num', 0)
                filename = f"episode{ep_num}_{step_label}.png" # matches regex logic in save_camera_images
                
                image_path = os.path.join(debug_image_dir, task_name, generate_id, filename)
                
                # C. Verify
                if os.path.exists(image_path):
                    is_success = self.verifier.verify(image_path, task_name)
                    if not is_success:
                        print(f"    -> ❌ VLM Verdict: REJECTED.")
                        all_tasks_passed = False
                        break 
                    else:
                        print(f"    -> ✅ VLM Verdict: PASSED.")
                else:
                    print(f"    -> ⚠️ Warning: Image not found at {image_path}. Skipping verify.")

            # Transition (过渡动作：抬手)
            if i < len(task_list) - 1: # 如果不是最后一个任务
                self._do_transition()

        # Save video
        # if self.env and hasattr(self.env, 'merge_pkl_to_hdf5_video'):
        if all_tasks_passed:
            print("\n>>> Merging frames into video...")
            self.env.merge_pkl_to_hdf5_video()
            print(">>> Video saved successfully!")
            return True
        else:
            print(f"\n>>> 🚫 Sequence Aborted (VLM Rejected). Discarding data...")
            
            # [关键] 删除这一集的临时缓存，防止占硬盘
            if hasattr(self.env, "remove_data_cache"):
                self.env.remove_data_cache()

            print("\n>>> Sequence Completed.")
            self.env.close()
            return False

    def _do_transition(self):
        """抬手，防止碰撞"""
        print("    -> Transitioning (Lifting Arms)...\n")
        try:
            self.env.move(self.env.move_by_displacement(arm_tag="left", z=0.2))
            self.env.move(self.env.move_by_displacement(arm_tag="right", z=0.2))
        except Exception:
            pass



if __name__ == "__main__":
    gemini_plan = ["place_mouse_pad", "place_object_basket"]
    
    executor = ChainExecutor(headless=True)
    
    # 1. 准备场景
    if executor.setup_super_scene(gemini_plan):
        # 2. 执行序列
        executor.run_sequence(gemini_plan)