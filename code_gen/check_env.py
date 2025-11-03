import sys

sys.path.append("./")

import sapien.core as sapien
from collections import OrderedDict
import pdb
from envs import *
import yaml
import importlib
import json
import traceback
import os
import time
import inspect
import shutil

# --- [新加入的库] ---
import threading
import queue
# --- [添加结束] ---

current_file_path = os.path.abspath(__file__)
parent_directory = os.path.dirname(current_file_path)

# --- (从 test_gen.py 复制所有辅助函数) ---

SCRIPT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "script")
CONFIGS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "task_config")
OBJECTS_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets/objects")


def enrich_actors(actor_list):
    """
    Enrich the actor list by adding 'functional_points' and 'contact_points'
    from the corresponding model metadata file, and remove the 'modelname' field
    to make it suitable for prompting.

    Args:
        actor_list (dict): Dictionary of actors with metadata.

    Returns:
        dict: Enriched actor list with additional keys and without 'modelname'.
    """
    enriched_actor_list = {}

    for actor_key, actor_info in actor_list.items():
        enriched_actor = actor_info.copy()
        model_name = actor_info.get("modelname")

        if model_name is not None and model_name != "None":
            points_info_path = os.path.join(OBJECTS_PATH, model_name, "points_info.json")

            if os.path.exists(points_info_path):
                try:
                    with open(points_info_path, 'r') as f:
                        points_info = json.load(f)

                    if "functional_points" in points_info:
                        enriched_actor["functional_points"] = points_info["functional_points"]

                    if "contact_points" in points_info:
                        contact_points = points_info["contact_points"]
                        valid_contact_points = any(
                            point.get("id") and len(point.get("id", [])) > 0 for point in contact_points
                        )
                        enriched_actor["contact_points"] = contact_points if valid_contact_points else None
                    else:
                        enriched_actor["contact_points"] = None

                except Exception as e:
                    print(f"Error reading points_info.json for {model_name}: {e}")
                    print(traceback.format_exc())
            else:
                print(f"Warning: File not found: {points_info_path}")
        else:
            print("modelname is None or invalid, skipping enrichment.")

        if "modelname" in enriched_actor:
            del enriched_actor["modelname"]

        enriched_actor_list[actor_key] = enriched_actor

    return enriched_actor_list


def class_decorator_gen(task_name):
    """
    Dynamically import and instantiate the task implementation from the code_gen module.

    Args:
        task_name (str): Name of the task.

    Returns:
        object: Instance of the task class.
    """
    envs_module = importlib.import_module(f"envs_gen.gpt_{task_name}")
    try:
        env_class = getattr(envs_module, f"gpt_{task_name}")
        return env_class()
    except:
        raise SystemExit("No such task")


def class_decorator_env(task_name):
    """
    Dynamically import and instantiate the task environment from the envs module.

    Args:
        task_name (str): Name of the task.

    Returns:
        object: Instance of the task class.
    """
    envs_module = importlib.import_module(f"envs.{task_name}")
    try:
        env_class = getattr(envs_module, task_name)
        return env_class()
    except:
        raise SystemExit("No such task")


def create_task_config(task_config_path, task_name):
    """
    通过复制模板来创建新的任务配置文件。

    Args:
        task_config_path (str): 目标配置文件的路径 (例如: "task_config/my_task.yml")。
        task_name (str): 任务名称 (在此版本中未使用，保留以兼容API)。
    """
    
    # 1. 从目标文件路径推断出源模板所在的目录
    #    例如: "task_config/my_task.yml" -> "task_config"
    config_dir = os.path.dirname(task_config_path)
    
    # 2. 构建源模板文件的路径
    #    例如: "task_config" + "_config_template.yml" -> "task_config/_config_template.yml"
    source_template_path = os.path.join(config_dir, "_config_template.yml")
    
    # 3. 执行复制操作 (cp source_template_path task_config_path)
    shutil.copy(source_template_path, task_config_path)

def get_embodiment_config(robot_file):
    """
    Load embodiment configuration from the robot folder.

    Args:
        robot_file (str): Path to the robot folder.

    Returns:
        dict: Robot configuration.
    """
    robot_config_file = os.path.join(robot_file, "config.yml")
    with open(robot_config_file, "r", encoding="utf-8") as f:
        return yaml.load(f.read(), Loader=yaml.FullLoader)


def setup_task_config(task_name):
    """
    Load or create a task configuration and set up robot embodiments.

    Args:
        task_name (str): Task name.

    Returns:
        tuple: (Task instance, task configuration dictionary)
    """
    task = class_decorator_gen(task_name)
    task_config_path = f"./task_config/{task_name}.yml"

    if not os.path.isfile(task_config_path):
        create_task_config(task_config_path, task_name)
        print(f"Task config file is missing, please check {task_config_path}")

    with open(task_config_path, "r", encoding="utf-8") as f:
        args = yaml.load(f.read(), Loader=yaml.FullLoader)

    args["domain_randomization"] = {
        "random_background": False,
        "cluttered_table": False,
        "clean_background_rate": 0.0,
        "random_head_camera_dis": 0,
        "random_table_height": 0.0,
        "random_light": False,
        "crazy_random_light_rate": 0.0,
        "random_embodiment": False,
    }

    embodiment_type = args.get("embodiment")
    embodiment_config_path = os.path.join("./task_config", "_embodiment_config.yml")
    with open(embodiment_config_path, "r", encoding="utf-8") as f:
        _embodiment_types = yaml.load(f.read(), Loader=yaml.FullLoader)

    def get_embodiment_file(embodiment_type):
        robot_file = _embodiment_types[embodiment_type]["file_path"]
        if robot_file is None:
            raise Exception("No embodiment files")
        return robot_file if os.path.isabs(robot_file) else os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", robot_file)
        )
    print("embodiment_type",embodiment_type)
    if len(embodiment_type) == 1:
        args["left_robot_file"] = get_embodiment_file(embodiment_type[0])
        args["right_robot_file"] = get_embodiment_file(embodiment_type[0])
        args["dual_arm_embodied"] = True
    elif len(embodiment_type) == 3:
        args["left_robot_file"] = get_embodiment_file(embodiment_type[0])
        args["right_robot_file"] = get_embodiment_file(embodiment_type[1])
        args["embodiment_dis"] = embodiment_type[2]
        args["dual_arm_embodied"] = False
    else:
        raise Exception(f"Embodiment items should be 1 or 3, Embodiment type{embodiment_type}")

    args["left_embodiment_config"] = get_embodiment_config(args["left_robot_file"])
    args["right_embodiment_config"] = get_embodiment_config(args["right_robot_file"])

    args["embodiment_name"] = (
        str(embodiment_type[0]) if len(embodiment_type) == 1
        else str(embodiment_type[0]) + "+" + str(embodiment_type[1])
    )

    args["need_plan"] = True
    args["save_path"] = "./data/test"
    args['task_name'] = task_name
    
    # 强制开启渲染，这样 self.viewer 才会被创建
    # 即使在无头服务器上，self.viewer 对象也会存在，只是 self.viewer.window 会是 None
    args["render_freq"] = 1 

    return task, args


# -----------------------------------------------------------------
# --- [新函数 v3]: 使用独立线程进行键盘监听 ---
# -----------------------------------------------------------------

# [新] 键盘监听线程函数
def keyboard_listener(key_queue, stop_event):
    """
    在一个单独的线程中运行，监听终端的 input()。
    """
    print("Keyboard listener started. Press 'h' for help, 'exit' to quit.")
    while not stop_event.is_set():
        try:
            # input() 会阻塞这个线程，直到用户按下回车
            command = input().strip().lower()
            if command:
                key_queue.put(command)
            if command == 'exit':
                break
        except EOFError: # 如果 stdin 关闭了
            break
    print("Keyboard listener stopping...")

def print_controls():
    print("\033[93m[Keyboard Controls] (Press key + Enter)\033[0m")
    print("  [1]     Select Left Arm")
    print("  [2]     Select Right Arm")
    print("  [h]     Show this help message")
    print("  [exit]  Quit the simulation")
    print("  --- (While arm selected) ---")
    print("  [w/s]   Move Forward/Backward (World Y)")
    print("  [a/d]   Move Left/Right (World X)")
    print("  [q/e]   Move Up/Down (World Z)")
    print("  [z/x]   Open/Close Gripper")

def check_scene(TASK_ENV, args):
    """
    加载环境，但不运行 play_once()。
    保持循环，并通过一个单独的线程监听终端输入来控制机械臂。
    """
    print(f"\033[93m[Start Scene Check for: {args['task_name']}]\033[0m")
    
    # 创建一个队列用于线程间通信
    key_queue = queue.Queue()
    # 创建一个事件用于停止线程
    stop_event = threading.Event()
    
    # 启动键盘监听线程
    listener_thread = threading.Thread(target=keyboard_listener, args=(key_queue, stop_event), daemon=True)
    listener_thread.start()

    try:
        # 1. 加载场景、机器人和物体
        print("Loading scene (calling setup_demo)...")
        TASK_ENV.setup_demo(seed=0, **args)
        
        print("\033[92mScene setup complete.\033[0m")
        print_controls()

        active_arm_tag = "left"  # 默认控制左臂
        move_step = 0.02         # 每次按键移动的距离 (0.02 = 2cm)

        print(f"\nControlling: \033[96mLEFT\033[0m arm (Press '2' to switch)")
        
        # 检查是否处于无头（headless）环境
        # 如果 viewer.window 是 None, 我们不能调用 viewer.render()
        is_headless = False
        if TASK_ENV.viewer.window is None:
            is_headless = True
            print("\033[91mHeadless environment detected. Viewer window is disabled.\033[0m")
            print("Disabling rendering inside move() functions to prevent crashes...")
            # 这个HACK是关键：它能防止 self.move() 内部的 render() 调用导致崩溃
            TASK_ENV.render_freq = 0
        else:
            print("GUI environment detected. Viewer window is active.")

        # 2. 保持循环, 并监听队列
        while True:
            key = None
            try:
                # 非阻塞地从队列获取命令
                key = key_queue.get_nowait()
            except queue.Empty:
                pass # 队列为空，什么也不做

            move_action = None
            gripper_action = None

            if key:
                print(f"Received command: '{key}'")
                # --- 机械臂选择 ---
                if key == '1':
                    active_arm_tag = "left"
                    print(f"Controlling: \033[96mLEFT\033[0m arm")
                elif key == '2':
                    active_arm_tag = "right"
                    print(f"Controlling: \033[95mRIGHT\033[0m arm")
                    
                # --- 笛卡尔空间运动 (World系) ---
                elif key == 'w': # +Y
                    move_action = TASK_ENV.move_by_displacement(arm_tag=active_arm_tag, y=move_step, move_axis='world')
                elif key == 's': # -Y
                    move_action = TASK_ENV.move_by_displacement(arm_tag=active_arm_tag, y=-move_step, move_axis='world')
                elif key == 'a': # -X
                    move_action = TASK_ENV.move_by_displacement(arm_tag=active_arm_tag, x=-move_step, move_axis='world')
                elif key == 'd': # +X
                    move_action = TASK_ENV.move_by_displacement(arm_tag=active_arm_tag, x=move_step, move_axis='world')
                elif key == 'q': # +Z
                    move_action = TASK_ENV.move_by_displacement(arm_tag=active_arm_tag, z=move_step, move_axis='world')
                elif key == 'e': # -Z
                    move_action = TASK_ENV.move_by_displacement(arm_tag=active_arm_tag, z=-move_step, move_axis='world')
                    
                # --- 夹爪控制 ---
                elif key == 'z': # Open
                    gripper_action = TASK_ENV.open_gripper(arm_tag=active_arm_tag)
                elif key == 'x': # Close
                    gripper_action = TASK_ENV.close_gripper(arm_tag=active_arm_tag)
                
                # --- 帮助和退出 ---
                elif key == 'h':
                    print_controls()
                elif key == 'exit':
                    print("Exit command received. Shutting down...")
                    break # 退出主循环

            # --- 执行动作 ---
            if move_action:
                print(f"Moving {active_arm_tag} arm...")
                TASK_ENV.move(move_action) # move() 是阻塞的
                print("Move complete.")
            elif gripper_action:
                print(f"Actuating {active_arm_tag} gripper...")
                TASK_ENV.move(gripper_action) # move() 是阻塞的
                print("Gripper action complete.")
            else:
                # 如果没有按键，就执行默认的"空"循环
                TASK_ENV.scene.step()
                TASK_ENV.scene.update_render()
                
                # 只有在非无头(有窗口)模式下才调用 viewer.render()
                if not is_headless:
                    TASK_ENV.viewer.render()
                    if TASK_ENV.viewer.closed: # 检查用户是否手动关闭了窗口
                        print("Viewer window was closed. Shutting down...")
                        break

    except KeyboardInterrupt:
        print("\nUser interrupted (Ctrl+C). Shutting down...")
    except Exception as e:
        print(f"\nAn error occurred during scene check:")
        print(traceback.format_exc())
    finally:
        # 3. 清理
        print("Cleaning up and closing environment...")
        stop_event.set() # 通知键盘监听线程退出
        TASK_ENV.close()
        if hasattr(TASK_ENV, 'viewer') and TASK_ENV.viewer and (not is_headless):
            TASK_ENV.viewer.close()
        print("\033[93m[Scene Check Finished]\033[0m")


# --- [主程序入口]: 调用新的 check_scene 函数 ---
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python check_env.py <task_name>")
        print("Example: python check_env.py clear_desktop")
        sys.exit(1)
        
    task_name = sys.argv[1]
    
    try:
        # 1. 加载所有配置 (和 test_gen.py 一样)
        task, args = setup_task_config(task_name)
        
        # 2. 调用新的检查函数，而不是 run()
        check_scene(task, args)
        
    except Exception as e:
        print(f"\nAn error occurred during setup:")
        print(traceback.format_exc())