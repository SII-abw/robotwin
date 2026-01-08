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



def load_task_class(task_file_name):
    """Dynamically loads the Task class from the file."""
    module_path = f"envs.{task_file_name}"
    try:
        module = importlib.import_module(module_path)
    except ImportError as e:
        print(f"Error importing {module_path}: {e}")
        return None

    for name, obj in inspect.getmembers(module, inspect.isclass):
        # Find the class that inherits from Base_Task or matches the filename
        if hasattr(obj, 'load_actors') and hasattr(obj, 'play_once'):
            return obj # returns <class 'type'>, not an instance of the class
    return None


def generate_code(task1_name, task2_name, las_error=None, message=None):
    """Generate code for robot task based on task info and previous errors."""
    if message is None:
        message = []
        
    # # Extract task information
    # task_name = task_info['task_name']
    # task_description = task_info['task_description']
    # current_code = task_info['current_code']
    
    # # Get the enriched actor_list
    # original_actor_list = task_info['actor_list']
    # actor_list = enrich_actors(original_actor_list)

    # print("actor_list: ", actor_list)
    
    # available_env_function = str(AVAILABLE_ENV_FUNCTION)
    # function_example = str(FUNCTION_EXAMPLE)

    
    try:
        task, args = setup_task_config(task1_name)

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
    # log_filename = f"{log_dir}/{task_info['task_name']}_{timestamp}.log"
    
    # Store all attempt records
    all_attempts = []

    print(">>> INITIALIZING ROBOTWIN CHAINING TEST")

    # 2. DEFINE TASKS
    task1_name = "place_mouse_pad"
    task2_name = "place_object_basket"
    
    Task1Class = load_task_class(task1_name)
    Task2Class = load_task_class(task2_name)

    if not Task1Class or not Task2Class:
        print("!!! Failed to load task classes.")
        return

    # 4. INSTANTIATE THE WORLD (Task 1 acts as the 'Container')
    print(f">>> Instantiating World with {task1_name}...")
    # We init Task 1. This creates the Sapien scene, robot, renderer, etc.
    # We pass headless=False so you can see the GUI if you have one, or render_freq=10
    env = Task1Class() 

    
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
