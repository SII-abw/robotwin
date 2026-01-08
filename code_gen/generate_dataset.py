import sys, os, time

# --- 1. 路径修复 (确保能导入 utils 和 code_gen) ---
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from code_gen.chain_executor import ChainExecutor
from code_gen.gemini_planner import GeminiPlanner

def generate_dataset():
    # --- 配置区域 ---
    # 如果没有 API Key，Planner 目前会返回硬编码的测试序列
    planner = GeminiPlanner() 
    
    executor = ChainExecutor(headless=True, enable_verification=False) # headless=True when in ssh
    
    # 定制指令集 (基于真实的 RoboTwin 任务库)
    instructions = [
        # --- Length: 2 ---
        # "First place the mouse on the pad, then put the cards in the basket.",

        # --- Length: 3 (Office Start) ---
        # 场景：开始工作，打开开关，整理鼠标，最后盖章
        "Get ready for work: Turn on the switch, place the mouse on the pad, and stamp the seal.",
        # Expected: ["turn_switch", "place_mouse_pad", "stamp_seal"]

        # # --- Length: 4 (Kitchen Prep) ---
        # # 场景：准备食物，打开微波炉，放面包，移开锅，放汉堡
        # "Prepare the meal: Open the microwave, place the bread in the skillet, lift the pot, and serve the burger and fries.",
        # # Expected: ["open_microwave", "place_bread_skillet", "lift_pot", "place_burger_fries"]

        # # --- Length: 5 (Room Tidying) ---
        # # 场景：清理杂物，倒垃圾，扶正瓶子，放鞋子，最后按闹钟
        # "Tidy up the room: Dump the bin, adjust the bottle, move the pill bottle to the pad, place the shoe, and click the alarm clock.",
        # # Expected: ["dump_bin_bigbin", "adjust_bottle", "move_pillbottle_pad", "place_shoe", "click_alarmclock"]

        # # --- Length: 6 (Inventory Process) ---
        # # 场景：流水线操作，排列积木，堆叠，传递，扫描，称重，按铃
        # "Process the items: Rank the blocks by color, stack two blocks, handover the block, scan the object, weigh it on the scale, and ring the bell.",
        # # Expected: ["blocks_ranking_rgb", "stack_blocks_two", "handover_block", "scan_object", "place_object_scale", "click_bell"]

        # # --- Length: 7 (Full Workstation Setup) ---
        # # 场景：极其复杂的桌面设置，涉及电脑、手机、订书机、风扇等
        # "Setup the workstation: Open the laptop, place the phone on the stand, move the stapler to the pad, press the stapler, place the fan, shake the bottle, and turn off the switch.",
        # # Expected: ["open_laptop", "place_phone_stand", "move_stapler_pad", "press_stapler", "place_fan", "shake_bottle", "turn_switch"]
    ]
    
    EPISODES_PER_INSTRUCTION = 1  # 每条指令生成几集数据 (测试时设小一点)
    
    print(f"Starting Data Generation Pipeline...")
    print(f"   Target: {len(instructions)} instructions x {EPISODES_PER_INSTRUCTION} episodes")

    for instr_idx, instr in enumerate(instructions):
        instr_idx = 3
        print(f"\n{'='*60}")
        print(f" [Instruction {instr_idx+1}] Processing: \"{instr}\"")
        print(f"{'='*60}")
        
        # # 规划 (Plan)
        # task_chain = planner.generate_plan(instr)
        # task_chain =  ['place_mouse_pad', 'place_object_basket'] # place_object_scale
        task_chain = ["turn_switch", "place_mouse_pad", "place_phone_stand"] # ["dump_bin_bigbin", "adjust_bottle", "move_pillbottle_pad", "place_shoe", "click_alarmclock"]
        print(f"Generated Plan: {task_chain}\n")


        if not task_chain:
            print("Planner failed to generate a valid plan. Skipping.")
            continue

        # 截取指令的前20个字符作为名字，避免文件名太长, e.g. "inst_0_place_mouse"
        safe_name = instr.replace(" ", "_").replace(",", "").lower()[:20]
        folder_name = f"inst_{instr_idx}_{safe_name}"
        
        print(f"Data will be saved to: data/chain_data/{folder_name}/")

        # execute
        # 目标是生成 EPISODES_PER_INSTRUCTION 集有效数据
        success_count = 0
        current_seed = 0
        
        # 防止死循环：如果连续失败 20 次就放弃这条指令
        max_attempts = EPISODES_PER_INSTRUCTION + 10
        attempts = 0

        while success_count < EPISODES_PER_INSTRUCTION and attempts < max_attempts:
            attempts += 1
            print(f"\n   🎬 Attempting to record Episode {success_count+1} (Seed {current_seed})...")
            
            # 初始化场景 (这一步最耗时，因为它要加载所有模型)
            success_setup = executor.setup_super_scene(
                task_chain, 
                group_name=folder_name,
                episode_id=current_seed
            ) 
            
            if success_setup:
                # 运行序列 & 自动保存数据 (save_data=True 在 executor 里已设置)
                is_valid = executor.run_sequence(task_chain)
                 
                if is_valid:
                     print("🎉 Episode Saved!")
                     success_count += 1  # 只有成功才计数
                else:
                     print("♻️ Episode Failed validation. Re-setting up scene with new seed...")
                     # 不计数，直接重试 (seed 会在循环底端自动 +1)
            else:
                print("   Scene setup failed.")
            
            current_seed += 1
            
            # 简单休眠防止过热
            time.sleep(1)

        if success_count == EPISODES_PER_INSTRUCTION:
            print(f"\n🎉 Done for 1 task! Check your data in: {os.path.join(root_dir, 'data', 'chain_data')}")

# python code_gen/generate_dataset.py
if __name__ == "__main__":
    generate_dataset()