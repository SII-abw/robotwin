import os, sys
import numpy as np
import sapien.core as sapien
# Import your existing rand_pose function. 
# Adjust the path if your create_actor.py is located elsewhere.

# --- 1. 路径修复 (确保能导入 utils 和 code_gen) ---
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)


from envs.utils.rand_create_actor import rand_pose 

def check_collision_with_prohibited(x, y, prohibited_areas, padding=0.0):
    """
    Checks if point (x, y) is inside any prohibited rectangular area.
    prohibited_areas format: [[x_min, y_min, x_max, y_max], ...]
    """
    if not prohibited_areas:
        return False
        
    for area in prohibited_areas:
        # area = [x_min, y_min, x_max, y_max]
        # Check if the point falls within the box (expanded by padding)
        if (area[0] - padding <= x <= area[2] + padding) and \
           (area[1] - padding <= y <= area[3] + padding):
            return True
    return False

def get_random_safe_pose(
    env, 
    xlim, 
    ylim, 
    zlim=[0.741], 
    qpos=[1, 0, 0, 0], 
    rotate_rand=False, 
    rotate_lim=[0, 0, 0],
    padding=0.05,
    max_retries=100
):
    """
    [Context-Aware Instantiation Algorithm]
    Generates a Pose using Rejection Sampling to ensure it does not collide 
    with any object in env.prohibited_area.
    """
    
    # 1. Get existing prohibited areas (accumulated from previous tasks)
    existing_areas = getattr(env, "prohibited_area", [])
    
    # [调试代码] 第一次运行时打印一下现在的禁区在哪里
    if max_retries == 100: # 只是为了少打几行log
        print(f"   [Debug] Current Prohibited Areas (Count {len(existing_areas)}):")
        for i, area in enumerate(existing_areas):
            # 打印格式: [x_min, y_min, x_max, y_max]
            print(f"      Area {i}: X[{area[0]:.2f}, {area[2]:.2f}] Y[{area[1]:.2f}, {area[3]:.2f}]")
    
    for _ in range(max_retries):
        # 2. Generate Candidate Pose (Position + Rotation)
        candidate_pose = rand_pose(
            xlim=np.array(xlim),
            ylim=np.array(ylim),
            zlim=np.array(zlim),
            qpos=qpos,
            rotate_rand=rotate_rand,
            rotate_lim=rotate_lim
        )
        
        # 3. Check Collision (using the center point x, y)
        cx, cy = candidate_pose.p[0], candidate_pose.p[1]
        
        if not check_collision_with_prohibited(cx, cy, existing_areas, padding=padding):
            return candidate_pose

    # 5. Fallback: If no safe spot is found, print warning and return a random one
    print(f"⚠️ [SceneUtils] Warning: Context-Aware Instantiation failed after {max_retries} tries. Placing anyway.")
    return rand_pose(
        xlim=np.array(xlim),
        ylim=np.array(ylim),
        zlim=np.array(zlim),
        qpos=qpos,
        rotate_rand=rotate_rand,
        rotate_lim=rotate_lim
    )