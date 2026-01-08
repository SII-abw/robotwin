import sys, os, json, argparse, re

# Add the project root directory to the system path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gpt_agent import *
from prompt import *
from task_info import *
from test_gen_code import *  

import PIL.Image
# import google.generativeai as genai
from google import genai

def call_gemini_vision(photo_path):
    """
    使用 Gemini Pro Vision 模型分析图片，并估算物体在机器人坐标系中的位置。
    """
    gemini_api = "AIzaSyAWHmsdAHFQHqBgjng4Oq_714pP4XQY-dA" # yaru
    if not gemini_api:
        print("Warning: GEMINI_API_KEY not found in environment variables.")
        return None

    # 2. 加载图片
    if not os.path.exists(photo_path):
        raise FileNotFoundError(f"Image not found at {photo_path}")
    
    img = PIL.Image.open(photo_path)

    # model = genai.GenerativeModel('gemini-3-pro-preview')

    # 4. 编写 Prompt (这是最关键的一步)
    # 我们需要定义坐标系，以便 Gemini 输出数值而不是自然语言
    prompt = """
        Analyze the provided top-down view of a robot workspace.
    
        **Coordinate System Definition (CRITICAL):**
        - **Y-axis (Depth - Forward/Backward):** - The **Bottom Edge** of the usable area is **Y = -0.2 meters**.
            - The **Top/Far Edge** of the usable area (furthest from robot) is **Y = 0.0 meters**.
            - Coordinates should range between -0.2 and 0.0.
            - Example: An object close to the robot is approx -0.18. An object far away is approx -0.02.
        - **X-axis (Lateral - Left/Right):** - The center line is X = 0.
            - Left edge is approx -0.25.
            - Right edge is approx +0.25.
        
        **Requirements:**
        1. **Position:** Estimate the 2D Position [x, y] in meters for both objects.
        2. **Rotation:** Estimate the Rotation (Yaw) in degrees for both objects (0 = pointing up/forward).
        3. **Size (Target Only):** Estimate the half **dimensions** of the target pad in meters along the X and Y axes.
        - Format: [length_in_x, length_in_y, thickness_in_z]
        4. Ignore color.
        
        **Output Format:**
        Return ONLY a valid JSON object.
        {
        "mouse": {
            "position": [float, float],
            "rotation": float
        },
        "target": {
            "position": [float, float],
            "rotation": float,
            "half_size": [float, float, float] 
        }
    }
    """

    print("Sending image to Gemini for analysis...")
    
    try:
        # 5. 调用 API
        client = genai.Client(api_key=gemini_api)
        response = client.models.generate_content(
            model="gemini-3-pro-preview",
            contents=[prompt, img],
        )
        response_text = response.text

        
        # 6. 清洗数据 (防止 Gemini 返回 ```json ... ``` 格式)
        # 使用正则表达式提取 JSON 部分
        json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
        if json_match:
            clean_json = json_match.group(0)
            data = json.loads(clean_json)
            return data
        else:
            print(f"Failed to parse JSON from Gemini response: {response_text}")
            return None

    except Exception as e:
        print(f"Error calling Gemini API: {e}")
        return None


def generate_code(task_info, las_error=None, message=None):
    """Generate code for robot task based on task info and previous errors."""
    if message is None:
        message = []
        
    # Extract task information
    task_name = task_info['task_name']
    task_description = task_info['task_description']
    current_code = task_info['current_code']
    
    # Get the enriched actor_list
    original_actor_list = task_info['actor_list']
    actor_list = enrich_actors(original_actor_list)

    # print("actor_list: ", actor_list)
    
    available_env_function = str(AVAILABLE_ENV_FUNCTION)
    function_example = str(FUNCTION_EXAMPLE)

    # Generate code based on error status
    if las_error is not None:
        # Handle error case - provide error info to improve generation
        Prompt = (
            f"The code is unsuccessful, \n# Last Error Message: \n{las_error}\n\n"
            f"# Task description: \n{task_description}\n\n"
            f"# Actor List: \n{actor_list}\n\n"
        )
    else:
        # First attempt case - create initial code file
        res = f'''
from envs._base_task import Base_Task
from envs.{task_name} import {task_name}
from envs.utils import *
import sapien

class gpt_{task_name}({task_name}):
    def play_once(self):
        pass
        '''

        file_name = f"envs_gen/gpt_{task_name}.py"
        with open(file_name, 'w',encoding='utf-8') as file:
            file.write(res)
        
        # Construct full prompt with all necessary information
        Prompt = (
            f"{BASIC_INFO}\n\n"
            f"# Task description: \n{task_description}\n\n"
            f"# Actor List: \n{actor_list}\n\n"
            f"# Available API: \n{available_env_function}\n\n"
            f"# Function Example: \n{function_example}\n\n"
            f"# Current Code:\n{current_code}"
        )


    # Add prompt to message history
    message.append({"role": "user", "content": Prompt})

#### comment out for debug purpose
    # Generate code using the model
    res = generate(message, gpt="gemini_api", temperature=1)
    
    # Extract the relevant portion of the generated code
    res = f'''
from envs._base_task import Base_Task
from envs.{task_name} import {task_name}
from envs.utils import *
import sapien

class gpt_{task_name}({task_name}):
    ''' + res[res.find('def play_once'):res.rfind("```")]
    
    # Save generated code to file
    file_name = f"envs_gen/gpt_{task_name}.py"
    with open(file_name, 'w',encoding='utf-8') as file:
        file.write(res)
    
    print("Task Name: ", task_name)
    print("Task Description: ", task_description)
    
    
    
    try:
        task, args = setup_task_config(task_name)

        # 将 Gemini 的视觉数据注入到 args 中
        if 'scene_config' in task_info:
            print("[TaskGen] Injecting scene_config into simulation args...")
            args['scene_config'] = task_info['scene_config']

        # Update this section to match the new return values of the run function
        # 启动仿真， run defined in test_gen_code.py
        success_rate, error_message, error_count, run_records = run(task, args)
        
        return res, success_rate, error_message, error_count, run_records
    except KeyboardInterrupt:
        print("Test interrupted by user")
        return res, 0, "Test interrupted by user", 20
    except Exception as e:
        import traceback
        error_trace = traceback.format_exc()
        print(f"Error occurred during testing: {e}\n{error_trace}")
        return res, 0, f"Error occurred during testing: {e}", 20,"fail"


def main(task_info_dic):
    """Main function to generate and test code for robot tasks."""
    # Initialize variables
    task_info = now_task_info = task_info_dic
    messages = [{"role": "system", "content": "You need to generate relevant code for some robot tasks in a robot simulation environment based on the provided API."}]
    generate_num = 3
    success_threshold = 0.5
    las_error_message = None
    suc_list = []
    task_name = task_info['task_name']
    task_description = task_info['task_description']
    
    # Store the best code and its success rate
    best_code = None
    best_success_rate = 0
    best_run_records = None
    
    # Create log file name with timestamp
    import datetime
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    log_dir = "envs_gen/logs"
    os.makedirs(log_dir, exist_ok=True)
    log_filename = f"{log_dir}/{task_info['task_name']}_{timestamp}.log"
    
    # Store all attempt records
    all_attempts = []
    
    # Try multiple generations until success or limit reached
    # 试错、迭代与自我修正
    # 将上一次的错误信息反馈给模型，让模型在下一次尝试中改进代码
    # for loop 决定了call 几次大模型
    # 比单纯生成 10 次然后挑最好的要强大得多，因为它具备根据错误自我进化的能力。
    print(f'entering for loop')
    for id in range(generate_num):
        print(f"Generate code for task: {task_info['task_name']} ({id+1}/{generate_num})")
        # Generate and test code
        # 调用 LLM（如 Gemini）生成代码，并立即在仿真环境中运行测试
        res_code, success_rate, las_error_message, error_count, run_records = generate_code(
            now_task_info, las_error_message, messages
        )

        suc_list.append(success_rate)
        
        # Record this attempt
        attempt_record = {
            "attempt_id": id + 1,
            "success_rate": success_rate,
            "error_message": las_error_message,
            "error_count": error_count,
            "code": res_code,
            "run_records": run_records
        }
        all_attempts.append(attempt_record)
        
        # Save best code
        # 只要生成的代码中有任何一次尝试的成功率大于 0（或者更准确地说，大于当前的 best_success_rate），
        # 即使最终没有达到 success_threshold，代码依然会被写入 envs_gen 文件夹。
        if success_rate > best_success_rate:
            best_success_rate = success_rate
            best_code = res_code # 之后写到envs_gen
            best_run_records = run_records
            print(f"New best code found, success rate: {best_success_rate}")
        
        # Check if generation was successful
        if success_rate >= success_threshold:
            print(f"Successfully generated code for task: {task_info['task_name']}")
            break
            
        # 核心机制：错误反馈与提示注入 (Error Feedback & Prompt Engineering)
        # Handle failure case
        print(f"Failed to generate code for task: {task_name} (attempt {id+1})\nError message: \n{las_error_message}")
        
        # Update task description and code for the next attempt
        print(f"Failed to generate code for task: {task_info['task_name']} {id}\nError massage: \n{las_error_message}")
        change_info = """The error may be caused by: 
1. pre_dis_axis is not set correctly in the place_actor function; 
2. the functional point is not set correctly in the place_actor function; 
3. The pre_dis or dis is not set correctly in the place_actor function;
4. The constrain is not set correctly in the place_actor function, free or align is not constantly fixed, if the code did not have above error, please try to set the constrain to another value.
5. The code didn't take into account the note given in the example function.
The task can be accomplished only through the existing API and example function, please do not use any other API that is not listed in the available API list and examples.\n"""
        now_task_info["task_description"] = f"{task_description}\nFailed to generate code, error message: {las_error_message}, error count: {str(error_count)}\n" + change_info
        now_task_info["current_code"] = res_code
    
    # Ensure the final saved code is the best one
    if best_code is not None:
        task_name = task_info['task_name']
        file_name = f"envs_gen/gpt_{task_name}.py"
        print(f"Saving best code, success rate: {best_success_rate}")
        with open(file_name, 'w',encoding='utf-8') as file:
            file.write(best_code)
    
    print(f"Best success rate: {best_success_rate}")
    print(f"All success rates: {suc_list}")
    
    # Save log data to file
    with open(log_filename, 'w',encoding='utf-8') as log_file:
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


def run_pipeline_with_photo(photo_path, current_task_info):
    # create alias not copy: task_info = now_task_info = task_info_dic
    # 1. 调用 Gemini API 解析图片
    # scene_data = call_gemini_vision(photo_path) 
    scene_data = {'mouse': {'position': [0.22, -0.14], 'rotation': 45.0}, \
                'target': {'position': [0.32, 0.09], 'rotation': 0.0, 'half_size': [0.11, 0.09, 0.002]}}
    print(f'scene_data {scene_data}') # {'mouse_pos': [-0.18, -0.15, 0.62], 'mouse_quat': [1, 0, 0, 0], 'pad_pos': [0.22, -0.18, 0.605], 'pad_quat': [1, 0, 0, 0]}
    save_path = "scene_data_cache.json"
    save_path = f"envs_gen/scene_data/vlm_{task_name}.json"
    with open(save_path, 'w') as f:
        json.dump(scene_data, f, indent=4)
    print(f"Data saved to {save_path}")
    
    # 2. 获取任务配置
    # 假设 task_info.py 里有 PLACE_MOUSE_PAD
    # current_task_info = PLACE_MOUSE_PAD

    # 3. 注入数据到环境描述中 (Prompt Engineering)
    # 这一步是为了让写代码的 LLM 知道物体大概在哪里，虽然它应该主要用 API 获取
    current_task_info['task_description'] += f"\n[Visual Context] Based on the photo, the mouse is roughly at {scene_data['mouse']['position']} and the pad is at {scene_data['target']['position']}."
    current_task_info['scene_config'] = scene_data

    # 4. 运行原本的代码生成逻辑
    # 这会生成 gpt_place_mouse_pad.py
    main(current_task_info) 
    
    # 5. 关键：运行生成的代码时，需要把 scene_data 传给环境
    # 这部分通常在 gpt_agent.run 或者 test_gen_code.run 里
    # 让它能接受 **kwargs 并传给 task.set_scene_config(kwargs)
    

# gpt_task.py 哪怕有内容也会被overwrite
if __name__ == "__main__":
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Process some integers.')
    parser.add_argument('task_name', type=str)
    now_task = None
    
    # Get task information based on task name
    try:
        task_name = parser.parse_args().task_name.upper()
        exec(f'now_task = {task_name}')
    except:
        raise ValueError("The task name is wrong.")

    # Run main function with task information
    # main(now_task)
    photo_path = 'input_images/mouse_pad_v2.jpg'
    run_pipeline_with_photo(photo_path, now_task)



"""
Usage:
python code_gen/task_generation.py place_mouse_pad
move_can_pot place_mouse_pad
"""
