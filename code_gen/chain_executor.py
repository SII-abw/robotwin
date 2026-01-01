import sys, os, importlib, inspect, yaml, time
import numpy as np
from test_gen_code import get_embodiment_config

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)


class ChainExecutor:
    def __init__(self, headless=True):
        self.headless = headless
        self.env = None
        self.loaded_classes = {} # 缓存类: {'place_mouse_pad': ClassObj}
        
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

    def _get_config(self, task_name):
        """生成任务配置"""
        task_config_path = os.path.join(root_dir, "task_config", f"{task_name}.yml")
        embodiment_config_path = os.path.join(root_dir, "task_config", "_embodiment_config.yml")
        
        # 1. 读取基础配置
        if os.path.exists(task_config_path):
            with open(task_config_path, "r", encoding="utf-8") as f:
                args = yaml.load(f.read(), Loader=yaml.FullLoader)
        else:
            args = {"embodiment": ["aloha"]} # 默认值

        # 2. 补全 Randomization (防止崩)
        args["domain_randomization"] = {
            "random_background": False, "cluttered_table": False, 
            "clean_background_rate": 0.0, "random_head_camera_dis": 0,
            "random_table_height": 0.0, "random_light": False,
            "crazy_random_light_rate": 0.0, "random_embodiment": False,
        }

        # 3. 解析机器人配置
        with open(embodiment_config_path, "r", encoding="utf-8") as f:
            emb_types = yaml.load(f.read(), Loader=yaml.FullLoader)
        
        e_type_list = args.get("embodiment", ["aloha"])
        
        def get_file(et): return os.path.join(root_dir, emb_types[et]["file_path"])
        
        if len(e_type_list) == 1:
            args["left_robot_file"] = get_file(e_type_list[0])
            args["right_robot_file"] = get_file(e_type_list[0])
            args["dual_arm_embodied"] = True
        
        # 加载机器人具体参数
        args["left_embodiment_config"] = get_embodiment_config(args["left_robot_file"])
        args["right_embodiment_config"] = get_embodiment_config(args["right_robot_file"])
        
        args["task_name"] = task_name
        # 关键：开启数据保存，但关闭窗口渲染
        args["save_data"] = True 
        args["save_path"] = os.path.join(root_dir, "data", "chain_data")
        args["render_freq"] = 0 if self.headless else 10
        
        return args

    def setup_super_scene(self, task_list):
        """
        初始化环境，并加载列表里所有任务的物体
        """
        if not task_list:
            return False

        first_task = task_list[0]
        FirstClass = self._load_task_class(first_task)
        
        if not FirstClass:
            print(f"!!! Fatal: Could not load first task {first_task}")
            return False

        # 1. 初始化世界 (使用第一个任务的配置)
        print(f">>> [Init] Creating World base on {first_task}...")
        self.env = FirstClass()
        config = self._get_config(first_task)
        self.env.setup_demo(**config)
        
        # 2. 注入后续任务的所有物体
        # 注意：从第二个任务开始遍历
        for t_name in task_list[1:]:
            print(f">>> [Inject] Loading actors for {t_name}...")
            TClass = self._load_task_class(t_name)
            if TClass:
                try:
                    # 这一步把物体加到 self.env 里
                    TClass.load_actors(self.env)
                except Exception as e:
                    print(f"Warning: Failed to inject actors for {t_name}: {e}")
        
        return True

    def run_sequence(self, task_list):
        """
        依次执行任务列表
        """
        if not self.env:
            print("Error: Environment not setup. Call setup_super_scene first.")
            return

        for i, task_name in enumerate(task_list):
            print(f"\n>>> [Step {i+1}/{len(task_list)}] Executing: {task_name}")
            
            TaskClass = self._load_task_class(task_name)
            
            # 2. 执行 play_once
            # 技巧：如果是第一个任务，它的逻辑就在 self.env 里
            # 如果是后续任务，我们需要用 TaskClass.play_once(self.env)
            try:
                if i == 0:
                    self.env.play_once()
                else:
                    TaskClass.play_once(self.env)
                print(f"    -> Success: {task_name}")
            except Exception as e:
                print(f"    -> Failed: {task_name} | Error: {e}")
                # 可以在这里决定是 break 还是 continue
                # break 

            # 3. Transition (过渡动作：抬手)
            if i < len(task_list) - 1: # 如果不是最后一个任务
                self._do_transition()

        # Save the video
        if self.env and hasattr(self.env, 'merge_pkl_to_hdf5_video'):
            print(">>> Merging frames into video...")
            try:
                self.env.merge_pkl_to_hdf5_video()
                print(">>> Video saved successfully!")
            except Exception as e:
                print(f"!!! Error saving video: {e}")

        print("\n>>> Sequence Completed.")
        self.env.close()

    def _do_transition(self):
        """抬手，防止碰撞"""
        print("    -> Transitioning (Lifting Arms)...")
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