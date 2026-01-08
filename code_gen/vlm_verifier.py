import os, time, sys
import PIL.Image
from google import genai
# import google.generativeai as genai

# 获取当前文件的绝对路径
current_dir = os.path.dirname(os.path.abspath(__file__))
# 获取父目录
root_dir = os.path.dirname(current_dir)
# 将根目录加入 Python 搜索路径
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.constants import gemini_api
from utils.task_specific_criteria import task_specific_prompts

if not gemini_api:
    print("Warning: GEMINI_API_KEY found in environment variables.")
    sys.exit(1)

if not task_specific_prompts:
    print("Warning: task_specific_prompts found in environment variables.")
    sys.exit(1)


class VLMVerifier:
    def __init__(self, model_name="gemini-3-pro-preview"): # gemini-2.5-flash
        """
        Flash 比 Pro 快很多
        Flash 的视觉理解能力对于“判断瓶子有没有倒”这种任务已经绰绰有余
        """
        self.client = genai.Client(api_key=gemini_api)
        # genai.configure(api_key=gemini_api)
        # self.model = genai.GenerativeModel(model_name)

        print(f"\n🤖 VLM Verifier initialized with {model_name}")

    def verify(self, image_path, task_name, custom_criteria=None):
        """
        输入一张图片和一个任务名，返回 True (通过) 或 False (失败)
        """
        if not os.path.exists(image_path):
            print(f"❌ Error: Image not found at {image_path}")
            return False

        print(f"VLM is inspecting image for task: {task_name}...")

        # 1. 构建 Prompt: 根据不同的任务定制不同的检查标准
        base_prompt = """
        You are a robot operation supervisor. Look at the provided image of the simulation state.
        Determine if the previous action was completed successfully and cleanly.
        """
        criteria = custom_criteria if custom_criteria else task_specific_prompts.get(task_name, "Verify: Does the scene look physically plausible and tidy? No object should be in an unstable state.")
        final_prompt = f"{base_prompt}\nSpecific Criteria: {criteria}\n\nRespond ONLY with 'YES' if the criteria are met, or 'NO' if they are not."

        # 2. 调用 VLM
        try:
            img = PIL.Image.open(image_path)
            response = self.client.models.generate_content(
                model="gemini-3-pro-preview",
                contents=[final_prompt, img],
            )
            # response = self.model.generate_content([final_prompt, img])
            result_text = response.text.strip().upper()
            
            # 3. 解析结果
            if "YES" in result_text:
                print("✅ VLM Verdict: PASS")
                return True
            else:
                print(f"❌ VLM Verdict: FAIL (Response: {result_text})")
                # 可选：为了调试，把失败的图片另存一份
                fail_path = image_path.replace(".jpg", "_Failed.jpg")
                img.save(fail_path)
                print(f"   -> Failed image saved to: {fail_path}")
                return False

        except Exception as e:
            print(f"⚠️ VLM API Error: {e}. Assuming failure for safety.")
            return False