import sys
import os
import importlib
import inspect
import numpy as np
import yaml  # Required for reading configs
import sapien.core as sapien
from test_gen_code import get_embodiment_config

# 1. SETUP PATHS
# Add the project root directory to the system path
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

def load_task_class(task_file_name):
    """Dynamically loads the Task class from envs/."""
    module_path = f"envs.{task_file_name}"
    try:
        module = importlib.import_module(module_path)
    except ImportError as e:
        print(f"Error importing {module_path}: {e}")
        return None

    for name, obj in inspect.getmembers(module, inspect.isclass):
        # Find class with specific methods, excluding Base_Task itself if imported
        if hasattr(obj, 'load_actors') and hasattr(obj, 'play_once') and name != 'Base_Task':
            return obj
    return None

def get_manual_task_config(task_name):
    """Generates config while forcing Headless Mode for SSH."""
    print(f">>> Generatng Config for {task_name}...")
    
    task_config_path = os.path.join(root_dir, "task_config", f"{task_name}.yml")
    embodiment_config_path = os.path.join(root_dir, "task_config", "_embodiment_config.yml")

    if not os.path.exists(task_config_path):
        print(f"!!! Warning: Config file not found at {task_config_path}. Using defaults.")
        args = {"embodiment": ["aloha"]}
    else:
        with open(task_config_path, "r", encoding="utf-8") as f:
            args = yaml.load(f.read(), Loader=yaml.FullLoader)

    # Set Domain Randomization Defaults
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

    with open(embodiment_config_path, "r", encoding="utf-8") as f:
        _embodiment_types = yaml.load(f.read(), Loader=yaml.FullLoader)

    embodiment_type = args.get("embodiment", ["aloha"])
    
    def get_embodiment_file(e_type):
        robot_file = _embodiment_types[e_type]["file_path"]
        return os.path.join(root_dir, robot_file)

    if len(embodiment_type) == 1:
        args["left_robot_file"] = get_embodiment_file(embodiment_type[0])
        args["right_robot_file"] = get_embodiment_file(embodiment_type[0])
        args["dual_arm_embodied"] = True
    elif len(embodiment_type) == 3:
        args["left_robot_file"] = get_embodiment_file(embodiment_type[0])
        args["right_robot_file"] = get_embodiment_file(embodiment_type[1])
        args["embodiment_dis"] = embodiment_type[2]
        args["dual_arm_embodied"] = False

    # This was missing and caused the KeyError
    print(f">>> Loading Embodiment Configs for {embodiment_type}...")
    args["left_embodiment_config"] = get_embodiment_config(args["left_robot_file"])
    args["right_embodiment_config"] = get_embodiment_config(args["right_robot_file"])
    
    args["embodiment_name"] = (
        str(embodiment_type[0]) if len(embodiment_type) == 1
        else str(embodiment_type[0]) + "+" + str(embodiment_type[1])
    )
    # --- FIX END ---

    args["task_name"] = task_name
    args["save_path"] = os.path.join(root_dir, "data", "test_chain")
    args["eval_mode"] = False
    args["render_freq"] = 0  # Headless Mode
    
    return args


def test_manual_chain():
    print(">>> INITIALIZING ROBOTWIN CHAINING TEST")

    # DEFINE TASKS
    task1_name = "place_mouse_pad"
    task2_name = "place_object_basket"

    # LOAD CLASSES
    Task1Class = load_task_class(task1_name)
    Task2Class = load_task_class(task2_name)

    if not Task1Class or not Task2Class:
        print("!!! Aborting: Could not load task classes.")
        return

    # ---------------------------------------------------------
    # STEP 1: PREPARE CONFIGURATION
    # ---------------------------------------------------------
    # We must generate the config dictionary BEFORE instantiating the env
    config_args = get_manual_task_config(task1_name)

    # ---------------------------------------------------------
    # STEP 2: INSTANTIATE WORLD (Task 1)
    # ---------------------------------------------------------
    print(f">>> Instantiating World with {task1_name}...")
    env = Task1Class()
    
    # Call setup_demo with the full configuration dictionary
    # This ensures _init_task_env_ receives 'domain_randomization', 'left_robot_file', etc.
    env.setup_demo(**config_args)

    print(">>> Task 1 Environment Initialized Successfully.")

    # ---------------------------------------------------------
    # STEP 3: INJECT TASK 2 ACTORS
    # ---------------------------------------------------------
    print(f">>> Injecting Actors from {task2_name}...")
    # Task2's load_actors expects 'self' to have scene, robot, etc.
    # 'env' has all of that now.
    try:
        Task2Class.load_actors(env)
    except Exception as e:
        print(f"!!! Error loading Task 2 actors: {e}")
        return

    # ---------------------------------------------------------
    # STEP 4: EXECUTE CHAIN
    # ---------------------------------------------------------
    
    # -- EXECUTE TASK 1 --
    print(f"\n>>> [STEP 1] Executing: {task1_name}")
    try:
        # play_once usually doesn't take args, but check your specific implementation
        env.play_once()
        print(">>> Task 1 Completed.")
    except Exception as e:
        print(f"!!! Task 1 Logic Failed: {e}")

    # -- TRANSITION --
    print("\n>>> Transitioning: Resetting Arms...")
    # Lift arms safely (using MoveByDisplacement logic from Base_Task)
    # We use 'env' as 'self' context.
    try:
        # Lift left arm 20cm
        # 让左臂的末端执行器（手）在 Z 轴（垂直方向）向上移动 0.2 米（即 20 厘米）。
        env.move(env.move_by_displacement(arm_tag="left", z=0.2))
        # Lift right arm 20cm
        # 让右臂垂直向上抬起 20 厘米。
        env.move(env.move_by_displacement(arm_tag="right", z=0.2))
    except Exception as e:
        print(f"Warning: Transition move failed: {e}")

    # -- EXECUTE TASK 2 --
    print(f"\n>>> [STEP 2] Executing: {task2_name}")
    try:
        # Run Task 2 logic on the existing environment
        Task2Class.play_once(env)
        print(">>> Task 2 Completed.")
    except Exception as e:
        print(f"!!! Task 2 Logic Failed: {e}")

    print("\n>>> CHAIN TEST COMPLETE")
    
    # Keep viewer alive
    if hasattr(env, 'viewer') and env.viewer:
        print("Press Ctrl+C to exit simulation.")
        while True:
            env.scene.step()
            env.scene.update_render()
            env.viewer.render()

if __name__ == "__main__":
    test_manual_chain()