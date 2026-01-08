import json, os, sys
from google import genai

# 1. 获取当前文件 (gemini_planner.py) 的绝对路径
current_dir = os.path.dirname(os.path.abspath(__file__))
# 2. 获取父目录 (即项目根目录 robotwin/)
root_dir = os.path.dirname(current_dir)
# 3. 将根目录加入 Python 搜索路径
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.known_tasks import TASK_REGISTRY


class GeminiPlanner:
    def __init__(self, model_name="gemini-1.5-pro-latest"):
        # 1. 定义技能库 TASK_REGISTRY: 把 RoboTwin 里现有的任务都列出来
        gemini_api = "AIzaSyAWHmsdAHFQHqBgjng4Oq_714pP4XQY-dA" # yaru
        if not gemini_api:
            print("Warning: GEMINI_API_KEY not found in environment variables.")
            return None
        self.available_tasks = TASK_REGISTRY
        self.client = genai.Client(api_key=gemini_api)

    def generate_plan(self, instruction):
        """
        输入: "Put the mouse on the pad and then clean up the toy."
        输出: ["place_mouse_pad", "place_object_basket"]
        """
        prompt = f"""
        You are a high-level robotic task planner.
        The robot has a library of primitive skills:
        {json.dumps(self.available_tasks, indent=2)}

        User Instruction: "{instruction}"

        Requirements:
        1. Decompose the instruction into a logical sequence of skills.
        2. Return ONLY a JSON list of task names. No markdown, no explanation.
        3. If the instruction cannot be fulfilled, return [].
        
        Example Output: ["place_mouse_pad", "place_object_basket"]
        """
        try:
            response = self.client.models.generate_content(
                model="gemini-3-pro-preview",
                contents=[prompt],
            )
            result = response.text
            plan = json.loads(result.strip('` \n'))
            # 验证生成的任务是否存在
            valid_plan = [t for t in plan if t in self.available_tasks]
            return valid_plan
        except Exception as e:
            print(f"Gemini Planning Error: {e}")
            return []

# python code_gen/gemini_planner.py
if __name__ == "__main__":
    planner = GeminiPlanner()
    plan = planner.generate_plan("Please put the mouse away and then tidy up the basket.")
    print(f"Generated Plan: {plan}")