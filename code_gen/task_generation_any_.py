import sys
import os
import json
import argparse
import datetime
import traceback
from typing import List, Dict, Any

# 假设其他模块都在父目录的
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 导入你提供的构建块
try:
    from gpt_agent import generate
    from prompt_template import (
        BASIC_INFO, AVAILABLE_ENV_FUNCTION, FUNCTION_EXAMPLE
    )
    from task_info_template import PICK_AND_PLACE_CODE_EXAMPLE, PICK_AND_PLACE_JSON
    from test_gen_code import* 
except ImportError as e:
    print(f"Error: Failed to import required modules. {e}")
    print("Please ensure gpt_agent.py, prompt_template.py, task_info_template.py, and test_gen_code.py are accessible.")
    sys.exit(1)


# --- 定义的参数键 ---
REQUIRED_KEYS = [
    [ # Keys for play_once (PICK_AND_PLACE_CODE_EXAMPLE[0])
    'tgt_object',
    'pre_grasp_dis',
    'grasp_dis',
    'contract_point_id_grasp',
    'move_by_displacement_z',
    'target',
    'target_func_point_id',
    'functional_point_id',
    'place_pre_dis',
    'place_dis'
    ],
    [
        "object_modelname",
        "object_mass",
        "object_is_static",
        "object_prohibit_padding",
        "container_modelname",
        "container_mass",
        "container_is_static",
        "container_prohibit_padding",
        "object_xlim",
        "object_ylim",
        "container_xlim",
        "container_ylim",
        "object_var_name",
        "container_var_name"
    ],
    [ # Keys for check_success (如果它是一个独立的模板)
      # 为了简单起见，我假设 check_success 和 load_actors 在同一个模板[1]中
      # 如果 check_success 有单独的键，请在这里添加它们
    ]
]

# --- 辅助函数：清理LLM的JSON输出 ---

def clean_json_string(json_string: str) -> str:
    """
    Cleans the JSON string returned by the LLM, removing markdown fences.
    """
    if "```json" in json_string:
        parts = json_string.split("```json")
        json_string = parts[1].rsplit("```", 1)[0].strip()
    return json_string

def parse_llm_json(json_string: str) -> Dict[str, Any]:
    """
    Robustly parses a JSON string from an LLM.
    """
    try:
        cleaned_str = clean_json_string(json_string)
        return json.loads(cleaned_str)
    except json.JSONDecodeError as e:
        print(f"--- JSON DECODE ERROR ---")
        print(f"Original string: {json_string}")
        print(f"Cleaned string: {cleaned_str}")
        print(f"Error: {e}")
        raise ValueError(f"Invalid JSON format received from LLM. Error: {e}")

# --- 函数 1: 创建 load_actors 的 Prompt (来自你的代码) ---

def create_load_actors_prompt(user_instruction: str) -> str:
    """
    Generates a prompt for an LLM based on user instruction and available assets.
    This prompt instructs the LLM to return a JSON configuration for the 'load_actors' template.
    """
    
    # 1. 动态获取所有可用的物体模型
    assets_path = "assets/objects"
    available_objects = []
    try:
        for item in os.listdir(assets_path):
            if os.path.isdir(os.path.join(assets_path, item)):
                available_objects.append(item)
    except FileNotFoundError:
        error_msg = f"Error: Asset directory not found at '{assets_path}'."
        print(error_msg)
        return f"ERROR: {error_msg}"
    except Exception as e:
        error_msg = f"Error: An exception occurred while reading the asset directory: {e}"
        print(error_msg)
        return f"ERROR: {error_msg}"

    if not available_objects:
        error_msg = f"Error: No object model subdirectories found in '{assets_path}'."
        print(error_msg)
        return f"ERROR: {error_msg}"

    object_list_str = ", ".join(f'"{obj}"' for obj in available_objects)

    # 2. 构建纯英文Prompt
    prompt = f"""
You are an AI assistant responsible for generating JSON configurations for a robotics simulation task.
Your goal is to analyze the user's instruction and generate a JSON config file for the 'load_actors' and 'check_success' functions.

**User Instruction:**
"{user_instruction}"

**Available Asset Models:**
You MUST select the 'object_modelname' and 'container_modelname' from the following list:
[ {object_list_str} ]

**Task:**
Analyze the user instruction and the available model list. Then, generate a single JSON object containing all the keys for BOTH load_actors and check_success (defined in REQUIRED_KEYS[1]).
Strictly follow the guidelines for each key.

**JSON Structure and Guidelines (for load_actors/check_success):**
{{
    "object_modelname": "str, the model name of the object to be picked. **Must** be selected from the 'Available Asset Models' list above.",
    "object_mass": "float, mass of the object (e.g., 0.01).",
    "object_is_static": "bool, must be `false` (as the object needs to be picked).",
    "object_prohibit_padding": "float, radius of the avoidance area for the object (e.g., 0.1).",
    
    "container_modelname": "str, the model name of the placement target (container or surface). **Must** be selected from the 'Available Asset Models' list above.",
    "container_mass": "float, mass of the container (e.g., 0.01).",
    "container_is_static": "bool, `true` if it is a fixed stand/surface, `false` if it is a movable tray.",
    "container_prohibit_padding": "float, radius of the avoidance area for the container (e.g., 0.05).",
    
    "object_xlim": "[float, float], the X-axis range [min, max] to place the object (e.g., [0.05, 0.25]).",
    "object_ylim": "[float, float], the Y-axis range [min, max] to place the object (e.g., [-0.2, 0.0]).",
    
    "container_xlim": "[float, float], the X-axis range [min, max] to place the container. **Note: Must not overlap with the object's zone**.",
    "container_ylim": "[float, float], the Y-axis range [min, max] to place the container. **Note: Must not overlap with the object's zone**.",
    
    "object_var_name": "str, a simple, valid Python variable name for the object (e.g., 'mouse', 'phone'). This name will be used in play_once and check_success.",
    "container_var_name": "str, a simple, valid Python variable name for the container (e.g., 'displaystand', 'stand'). This name will be used in play_once and check_success.",

    "object_func_point_id": "int, functional point ID for the object (e.g., 0).",
    "container_func_point_id": "int, functional point ID for the container (e.g., 0).",
    "distance_tolerance": "float, success threshold distance (e.g., 0.04)."
}}

**Important Rules:**
- Ensure the two zones (`object_xlim`/`object_ylim` and `container_xlim`/`container_ylim`) are **completely separate** to avoid initial collisions.
- `object_var_name` and `container_var_name` must be simple and descriptive.

**Output Format:**
You must only return a single, valid JSON object. Do not include any explanatory text, code block markers (```json), or anything else.
"""
    return prompt.strip()

# --- 函数 2 & 3: 解析JSON并填充模板 (来自你的代码) ---

def _fill_template(json_string: str, template: str, keys: List[str], use_repr=False) -> (str, Dict[str, Any]):
    """Helper function to parse JSON and fill a code template."""
    params = parse_llm_json(json_string)

    if not isinstance(params, dict):
        raise ValueError(f"Invalid JSON type. Expected a dictionary, got {type(params).__name__}.")

    missing_keys = [key for key in keys if key not in params]
    if missing_keys:
        raise ValueError(f"Missing required parameters in JSON: {', '.join(missing_keys)}")

    code = template
    for key in keys:
        value = params[key]
        placeholder_line = f"{key}=PLACEHOLDER"
        if use_repr:
            replacement_line = f"{key}={repr(value)}"
        else:
            replacement_line = f"{key}={value}"
        code = code.replace(placeholder_line, replacement_line)

    return code, params

def generate_pick_and_place_execute_code(json_string: str) -> (str, Dict[str, Any]):
    """
    Parses LLM JSON and fills the play_once template (EXAMPLE[0]).
    """
    return _fill_template(json_string, PICK_AND_PLACE_CODE_EXAMPLE[0], REQUIRED_KEYS[0])

def generate_pick_and_place_env_code(json_string: str) -> (str, Dict[str, Any]):
    """
    Parses LLM JSON and fills the load_actors/check_success template (EXAMPLE[1]).
    """
    # 假设 EXAMPLE[1] 模板需要 REQUIRED_KEYS[1] 中的所有键
    # 如果 check_success 的键不同，你需要合并列表
    all_env_keys = REQUIRED_KEYS[1] # + REQUIRED_KEYS[2] (if separate)
    return _fill_template(json_string, PICK_AND_PLACE_CODE_EXAMPLE[1], all_env_keys,use_repr=True)

# --- 函数 4: 创建 Task Info (来自你的代码) ---

def generate_task_info(load_actors_json: dict) -> dict:
    """
    Populates the task_info template based on the load_actors output JSON.
    """
    try:
        obj_var = load_actors_json["object_var_name"]
        con_var = load_actors_json["container_var_name"]
        obj_model = load_actors_json["object_modelname"]
        con_model = load_actors_json["container_modelname"]
        
    except KeyError as e:
        print(f"Error: 'load_actors_json' missing key: {e}")
        return None

    # 创建任务描述
    task_description = (
        f"Use appropriate arm to place the {obj_var} on the {con_var}. "
        f"Grasp the {obj_var} with the specified arm. "
        f"Place the {obj_var} onto the {con_var}."
    )

    task_info = {
        "task_name": f"place_{obj_var}_{con_var}",
        "task_description": task_description,
        "current_code": PICK_AND_PLACE_CODE_EXAMPLE[0], # 仅作为 play_once 的模板
        "actor_list": {
            f"self.{obj_var}": {
                "name": obj_var,
                "description": "The object that needs to be placed on the container.",
                "modelname": obj_model
            },
            f"self.{con_var}": {
                "name": con_var,
                "description": "The container where the object needs to be placed.",
                "modelname": con_model
            }
        }
    }
    return task_info

# --- 函数 5: 生成和测试 'play_once' (重构自你的 'generate_code') ---

def generate_and_test_play_once(
    task_info: dict,
    env_code_str: str,
    generated_file_path: str,
    las_error: str = None,
    message: List[Dict[str, str]] = None
) -> (str, float, str, int, Any):
    """
    Generates 'play_once' code, assembles the full class, and tests it.
    """
    if message is None:
        message = []
        
    task_name = task_info['task_name']
    task_description = task_info['task_description']
    current_json = PICK_AND_PLACE_JSON
    
    original_actor_list = task_info['actor_list']
    actor_list = enrich_actors(original_actor_list)
    available_env_function = str(AVAILABLE_ENV_FUNCTION)
    function_example = str(FUNCTION_EXAMPLE)

    # 1. 构建 Prompt (与你的原代码相同)
    if las_error is not None:
        Prompt = (
            f"The code is unsuccessful, \n# Last Error Message: \n{las_error}\n\n"
            f"# Task description: \n{task_description}\n\n"
            f"# Actor List: \n{actor_list}\n\n"
        )
    else:
        # 第一次尝试的Prompt
        Prompt = (
            f"{BASIC_INFO}\n\n"
            f"# Task description: \n{task_description}\n\n"
            f"# Actor List: \n{actor_list}\n\n"
            f"# Available API: \n{available_env_function}\n\n"
            f"# Function Example: \n{function_example}\n\n"
            f"# Code Template:\n{PICK_AND_PLACE_CODE_EXAMPLE[0]}"
            f"# Current Json:\n{current_json}"
        )

    message.append({"role": "user", "content": Prompt})

    # 2. LLM Call 2: 生成 'play_once' JSON
    res_json_str = generate(message, gpt="deepseek", temperature=0)
    
    # 3. 解析 'play_once' JSON 并填充模板
    try:
        play_once_code, current_json = generate_pick_and_place_execute_code(res_json_str)
    except ValueError as e:
        return "", 0, str(e), 1, "fail" # 返回失败

    # 4. **关键步骤：组装完整的类**
    # 假设 {task_name} 在基础环境中不存在，我们继承 Base_Task
    full_code = f"""
from envs._base_task import Base_Task
from envs.utils import *
import sapien
import numpy as np # 确保导入 numpy
import glob

# 这是一个完全生成的类
class gpt_{task_name}(Base_Task):

    # --- 从 LLM Call 1 生成的代码 ---
    {env_code_str}

    # --- 从 LLM Call 2 生成的代码 ---
    {play_once_code}
"""
    
    # 5. 保存完整的代码文件 (总是覆盖)
    with open(generated_file_path, 'w', encoding='utf-8') as file:
        file.write(full_code)
    
    print(f"Full code generated and saved to: {generated_file_path}")

    # 6. 执行测试
    try:
        # **关键修改：**
        # 告诉 setup_task_config 加载我们新生成的模块
        # 我们传入 task_name（例如 "place_mouse_stand"）
        # 它应该知道去加载 "envs_gen.gpt_place_mouse_stand"
        task, args = setup_task_config(task_name)
        
        success_rate, error_message, error_count, run_records = run(task, args)
        
        return full_code, success_rate, error_message, error_count, run_records
    
    except KeyboardInterrupt:
        print("Test interrupted by user")
        return full_code, 0, "Test interrupted by user", 20, "fail"
    except Exception as e:
        error_trace = traceback.format_exc()
        print(f"Error occurred during testing: {e}\n{error_trace}")
        return full_code, 0, f"Error occurred during testing: {e}", 20, "fail"

# --- 函数 6: 'play_once' 的重试循环 (重构自你的 'main') ---

def play_once_generation_loop(task_info: dict, env_code_str: str, generated_file_path: str):
    """
    Main loop to generate and test 'play_once' code.
    """
    messages = [{"role": "system", "content": "You need to generate relevant code for some robot tasks in a robot simulation environment based on the provided API."}]
    generate_num = 10
    success_threshold = 0.5
    las_error_message = None
    suc_list = []
    task_name = task_info['task_name']
    task_description = task_info['task_description']
    
    best_code = None
    best_success_rate = 0
    best_run_records = None
    
    # 创建日志文件
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    log_dir = "envs_gen/logs"
    os.makedirs(log_dir, exist_ok=True)
    log_filename = f"{log_dir}/{task_info['task_name']}_{timestamp}.log"
    
    all_attempts = []
    
    for id in range(generate_num):
        print(f"\n--- Generating play_once: Attempt {id+1}/{generate_num} ---")
        
        # 生成并测试 'play_once'
        res_code_full, success_rate, las_error_message, error_count, run_records = generate_and_test_play_once(
            task_info, env_code_str, generated_file_path, las_error_message, messages
        )

        suc_list.append(success_rate)
        
        attempt_record = {
            "attempt_id": id + 1,
            "success_rate": success_rate,
            "error_message": las_error_message,
            "error_count": error_count,
            "code": res_code_full, # 保存完整的代码
            "run_records": run_records
        }
        all_attempts.append(attempt_record)
        
        if success_rate > best_success_rate:
            best_success_rate = success_rate
            best_code = res_code_full
            best_run_records = run_records
            print(f"New best code found, success rate: {best_success_rate}")
        
        if success_rate >= success_threshold:
            print(f"Successfully generated code for task: {task_info['task_name']}")
            break
            
        print(f"Failed to generate play_once (attempt {id+1})\nError message: \n{las_error_message}")
        
        # 准备下一次尝试的
        change_info = """The error may be caused by: 
0. you select the wrong target which not in actor list
1. pre_dis_axis is not set correctly in the place_actor function; 
2. the functional point or target_pose is not set correctly in the place_actor function; 
3. The pre_dis or dis is not set correctly in the place_actor function;
4. The constrain is not set correctly in the place_actor function, free or align is not constantly fixed, if the code did not have above error, please try to set the constrain to another value.
5. The code didn't take into account the note given in the example function.
The task can be accomplished only through the existing API and example function, please do not use any other API that is not listed in the available API list and examples.\n"""
        task_info["task_description"] = f"{task_description}\nFailed to generate code, error message: {las_error_message}, error count: {str(error_count)}\n" + change_info
        task_info["current_code"] = res_code_full # 应该用失败的代码吗？你的原代码是这样做的
    
    # 确保保存的是最佳代码
    if best_code is not None:
        print(f"Saving best code (success rate: {best_success_rate}) to: {generated_file_path}")
        with open(generated_file_path, 'w', encoding='utf-8') as file:
            file.write(best_code)
    
    print(f"Best success rate: {best_success_rate}")
    print(f"All success rates: {suc_list}")
    
    # 保存日志
    with open(log_filename, 'w', encoding='utf-8') as log_file:
        log_data = {
            "task_name": task_info['task_name'],
            "task_description": task_info['task_description'],
            "best_success_rate": best_success_rate,
            "success_rates": suc_list,
            "best_code": best_code,
            "best_run_records": best_run_records,
            "all_attempts": all_attempts
        }
        json.dump(log_data, log_file, indent=2)
        
    print(f"Log has been saved to: {log_filename}")
    
    return best_success_rate, suc_list, best_code, best_run_records

# --- 函数 7: 完整工作流编排 ---

def run_full_workflow(user_instruction: str):
    """
    Orchestrates the entire code generation workflow.
    """
    print(f"--- Starting Full Workflow ---")
    print(f"Instruction: \"{user_instruction}\"")
    os.makedirs("envs_gen", exist_ok=True) # 确保目录存在
    
    try:
        # --- 步骤 1: LLM Call 1 -> 生成 Env JSON ---
        print("\nStep 1/4: Generating environment config (load_actors/check_success)...")
        load_actors_prompt = create_load_actors_prompt(user_instruction)
        if "ERROR:" in load_actors_prompt:
            print(f"Failed to create prompt: {load_actors_prompt}")
            return

        load_actors_json_str = generate([{"role": "user", "content": load_actors_prompt}], gpt="deepseek")
        print("Raw Env JSON received from LLM.")

        # --- 步骤 2: 解析 Env JSON -> 生成 Env Code 和 Task Info ---
        print("Step 2/4: Parsing Env JSON and generating Env Code...")
        # env_code_str 是填充了模板[1]的方法字符串
        env_code_str, load_actors_params = generate_pick_and_place_env_code(load_actors_json_str)
        print("Env Code (load_actors/check_success) generated.")
        
        task_info = generate_task_info(load_actors_params)
        if task_info is None:
            raise ValueError("Failed to generate task_info from load_actors JSON.")
        
        task_name = task_info['task_name']
        generated_file_path = f"envs_gen/gpt_{task_name}.py"
        print(f"Task Name: {task_name}")
        print(f"Generated file will be: {generated_file_path}")

        # --- 步骤 3: LLM Call 2 (Loop) -> 生成 Play_once 并测试 ---
        print("Step 3/4: Starting generation loop for 'play_once'...")
        best_success_rate, _, _, _ = play_once_generation_loop(
            task_info, 
            env_code_str, 
            generated_file_path
        )

        # --- 步骤 4: 最终报告 ---
        print("\nStep 4/4: Workflow Complete.")
        print(f"Task: {task_name}")
        print(f"Best Success Rate: {best_success_rate * 100:.2f}%")
        print(f"Final code saved to: {generated_file_path}")

    except Exception as e:
        print(f"\n--- CRITICAL WORKFLOW ERROR ---")
        print(f"An error occurred: {e}")
        traceback.print_exc()

# --- 主入口点 ---

if __name__ == "__main__":
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='Generate and test robot task code from a user instruction.')
    parser.add_argument('instruction', type=str, help='The natural language instruction for the task (e.g., "put the mouse on the stand")')
    
    args = parser.parse_args()

    # 运行完整的工作流
    run_full_workflow(args.instruction)