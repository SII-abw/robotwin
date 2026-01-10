import sys, os
from ._base_task import Base_Task
from .utils import *
import sapien
import math, sys
from ._GLOBAL_CONFIGS import *
from copy import deepcopy
import numpy as np

# --- 1. 路径修复 (确保能导入 utils 和 code_gen) ---
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose



class place_mouse_pad(Base_Task):
    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)


    # def load_actors(self):
    #     """
    #     主要目的是在场景中加载并放置两个物体：一个鼠标（Mouse）和一个目标区域（鼠标垫/Target Box）。
    #     """
    #     # arm_tag = ArmTag("right" if self.mouse.get_pose().p[0] > 0 else "left")
    #     # json file is left
    #     cache_path = f"envs_gen/scene_data/vlm_PLACE_MOUSE_PAD.json"
    #     scene_data = None
    #     if os.path.exists(cache_path):
    #         print(f"Loading scene data from {cache_path}...")
    #         with open(cache_path, 'r') as f:
    #             scene_data = json.load(f)
    #     else:
    #         print("No scene data found, using random generation.")
        
    #     mouse_info = scene_data['mouse']
    #     mx, my = mouse_info['position']

    #     rand_pos = rand_pose(
    #         xlim=[-0.25, 0.25],
    #         ylim=[-0.2, 0.0],
    #         qpos=[0.5, 0.5, 0.5, 0.5], # 人工校准值，它的作用是先把鼠标“放平”
    #         rotate_rand=True,
    #         rotate_lim=[0, 3.14, 0], # 随机旋转
    #     )
    #     # $$\text{最终四元数} = \text{校准四元数} \times \text{随机旋转四元数}$$

    #     self.mouse_id = np.random.choice([0, 1, 2], 1)[0]
    #     self.mouse = create_actor(
    #         scene=self,
    #         pose=rand_pos,
    #         modelname="047_mouse",
    #         convex=True,
    #         model_id=self.mouse_id,
    #     )
    #     self.mouse.set_mass(0.05)

    #     current_pose = self.mouse.actor.get_pose()

    #     # 如果鼠标在右侧 (>0)，目标区域也设在右侧 [0.05, 0.25]
    #     # 如果鼠标在左侧，目标区域也设在左侧 [-0.25, -0.05]
    #     if mx > 0:
    #         xlim = [0.05, 0.25]
    #     else:
    #         xlim = [-0.25, -0.05]
        
    #     new_position = [mx, my, current_pose.p[2]]
    #     new_pose = sapien.Pose(new_position, current_pose.q) # old rotation
    #     # new_pose = sapien.Pose([mx, my, 0.741], [0.326383, 0.326383, 0.627275, 0.627275])
    #     self.mouse.set_pose(new_pose)


    #     target_info = scene_data['target']
    #     raw_tx = target_info['position'][0]
    #     # 限制 Y 在桌子深度内
    #     ty = np.clip(target_info['position'][1], -0.2, 0.0)

    #     # 限制 X 在鼠标的同一侧 (保持原有逻辑)
    #     # 如果鼠标在右 (>0)，目标必须在 [0.05, 0.25]
    #     # 如果鼠标在左 (<=0)，目标必须在 [-0.25, -0.05]
    #     if mx > 0:
    #         tx = np.clip(raw_tx, 0.05, 0.25)
    #     else:
    #         tx = np.clip(raw_tx, -0.25, -0.05)

    #     dist = np.sqrt((tx - mx)**2 + (ty - my)**2)

    #     # 如果距离小于 10cm (0.1)，强制移动 Target
    #     if dist < 0.1:
    #         print(f"Warning: Target too close to Mouse ({dist:.3f}m). Shifting target...")
            
    #         # 策略：沿 Y 轴把 Target 挪远
    #         # 如果 Mouse 在后半段 (-0.1 到 0), Target 往前挪 (-0.2 方向)
    #         # 如果 Mouse 在前半段 (-0.2 到 -0.1), Target 往后挪 (0.0 方向)
    #         if my > -0.1:
    #             ty = my - 0.12 # 挪远 12cm
    #         else:
    #             ty = my + 0.12
            
    #         # 再次确保不出界
    #         ty = np.clip(ty, -0.2, 0.0)
            
    #         # 更新 x 轴，如果挪完之后还是太近，稍微错开一点 x
    #         if abs(tx - mx) < 0.02:
    #             tx = tx + 0.05 if tx < 0.2 else tx - 0.05

    #     half_size = target_info['half_size']
    #     z_height = 0.741

    #     colors = {
    #         "Red": (1, 0, 0),
    #         "Green": (0, 1, 0),
    #         "Blue": (0, 0, 1),
    #         "Yellow": (1, 1, 0),
    #         "Cyan": (0, 1, 1),
    #         "Magenta": (1, 0, 1),
    #         "Black": (0, 0, 0),
    #         "Gray": (0.5, 0.5, 0.5),
    #     }

    #     color_items = list(colors.items())
    #     color_index = np.random.choice(len(color_items))
    #     self.color_name, self.color_value = color_items[color_index]

    #     t_rot = target_info.get('rotation', 0)
    #     t_theta = np.radians(t_rot)
    #     # 简单的绕 Z 轴旋转四元数计算
    #     target_quat = [np.cos(t_theta/2), 0, 0, np.sin(t_theta/2)]

    #     target_pose = sapien.Pose([tx, ty, z_height], target_quat)

    #     # 鼠标垫: 扁平的长方体盒子
    #     # half_size = [0.035, 0.065, 0.0005]
    #     self.target = create_box(
    #         scene=self,
    #         pose=target_pose, # target_rand_pose,
    #         half_size=half_size,
    #         color=self.color_value,
    #         name="box",
    #         is_static=True,
    #     )

    #     # 调用 add_prohibit_area 将鼠标和鼠标垫周围设为禁区（padding 分别为 0.03 和 0.12）。
    #     # 这通常用于运动规划，告诉机器人在生成初始路径或放置其他物体时避开这些区域
    #     self.add_prohibit_area(self.target, padding=0.12)
    #     self.add_prohibit_area(self.mouse, padding=0.03)

    #     # Construct target pose with position from target object and identity orientation
    #     self.target_pose = self.target.get_pose().p.tolist() + [0, 0, 0, 1]

    # def load_actors(self):
    #     rand_pos = rand_pose(
    #         xlim=[-0.25, 0.25],
    #         ylim=[-0.2, 0.0],
    #         qpos=[0.5, 0.5, 0.5, 0.5],
    #         rotate_rand=True,
    #         rotate_lim=[0, 3.14, 0],
    #     )
    #     while abs(rand_pos.p[0]) < 0.05:
    #         rand_pos = rand_pose(
    #             xlim=[-0.25, 0.25],
    #             ylim=[-0.2, 0.0],
    #             qpos=[0.5, 0.5, 0.5, 0.5],
    #             rotate_rand=True,
    #             rotate_lim=[0, np.pi / 4, 0],
    #         )

    #     self.mouse_id = np.random.choice([0, 1, 2], 1)[0]
    #     self.mouse = create_actor(
    #         scene=self,
    #         pose=rand_pos,
    #         modelname="047_mouse",
    #         convex=True,
    #         model_id=self.mouse_id,
    #     )
    #     self.mouse.set_mass(0.05)

    #     if rand_pos.p[0] > 0:
    #         xlim = [0.05, 0.25]
    #     else:
    #         xlim = [-0.25, -0.05]
    #     target_rand_pose = rand_pose(
    #         xlim=xlim,
    #         ylim=[-0.2, 0.0],
    #         qpos=[1, 0, 0, 0],
    #         rotate_rand=False,
    #     )
    #     while (np.sqrt((target_rand_pose.p[0] - rand_pos.p[0])**2 + (target_rand_pose.p[1] - rand_pos.p[1])**2) < 0.1):
    #         target_rand_pose = rand_pose(
    #             xlim=xlim,
    #             ylim=[-0.2, 0.0],
    #             qpos=[1, 0, 0, 0],
    #             rotate_rand=False,
    #         )

    #     colors = {
    #         "Red": (1, 0, 0),
    #         "Green": (0, 1, 0),
    #         "Blue": (0, 0, 1),
    #         "Yellow": (1, 1, 0),
    #         "Cyan": (0, 1, 1),
    #         "Magenta": (1, 0, 1),
    #         "Black": (0, 0, 0),
    #         "Gray": (0.5, 0.5, 0.5),
    #     }

    #     color_items = list(colors.items())
    #     color_index = np.random.choice(len(color_items))
    #     self.color_name, self.color_value = color_items[color_index]

    #     half_size = [0.035, 0.065, 0.0005]
    #     self.target = create_box(
    #         scene=self,
    #         pose=target_rand_pose,
    #         half_size=half_size,
    #         color=self.color_value,
    #         name="box",
    #         is_static=True,
    #     )
    #     self.add_prohibit_area(self.target, padding=0.12)
    #     self.add_prohibit_area(self.mouse, padding=0.03)
    #     # Construct target pose with position from target object and identity orientation
    #     self.target_pose = self.target.get_pose().p.tolist() + [0, 0, 0, 1]




    def load_actors(self):
        # --- 1. 加载鼠标 (Mouse) ---
        
        # 逻辑优化：为了避开中心区域 (abs(x) < 0.05)，我们直接随机选边
        side = np.random.choice(["left", "right"])
        if side == "left":
            mouse_xlim = [-0.25, -0.05]
        else:
            mouse_xlim = [0.05, 0.25]

        # 计算安全位置 (会自动避开 Task 1 的 Switch)
        mouse_pose = get_random_safe_pose(
            self,
            xlim=mouse_xlim,
            ylim=[-0.2, 0.0],
            qpos=[0.5, 0.5, 0.5, 0.5], # 原始代码的朝向
            rotate_rand=True,
            rotate_lim=[0, 3.14, 0],   # 原始代码的旋转限制
            padding=0.05
        )

        self.mouse_id = np.random.choice([0, 1, 2], 1)[0]
        self.mouse = create_actor(
            scene=self,
            pose=mouse_pose,
            modelname="047_mouse",
            convex=True,
            model_id=self.mouse_id,
        )
        self.mouse.set_mass(0.05)
        
        # 这里的 padding=0.1 实际上实现了原代码 "垫子离鼠标至少 10cm" 的逻辑
        self.add_prohibit_area(self.mouse, padding=0.05)

        # --- 2. 加载鼠标垫/目标 (Target Box) ---

        # 确定垫子的生成区域 (通常和鼠标在同一侧)
        # 注意：mouse_pose.p[0] 已经是生成的安全坐标了
        if mouse_pose.p[0] > 0:
            target_xlim = [0.05, 0.25]
        else:
            target_xlim = [-0.25, -0.05]

        # 计算垫子位置
        # 它会避开 Switch (Task 1) 和 Mouse (刚才注册的，且带有 0.1 的 padding)
        target_pose = get_random_safe_pose(
            self,
            xlim=target_xlim,
            ylim=[-0.2, 0.0],
            qpos=[1, 0, 0, 0],
            rotate_rand=False,
            padding=0.05
        )

        colors = {
            "Red": (1, 0, 0), "Green": (0, 1, 0), "Blue": (0, 0, 1),
            "Yellow": (1, 1, 0), "Cyan": (0, 1, 1), "Magenta": (1, 0, 1),
            "Black": (0, 0, 0), "Gray": (0.5, 0.5, 0.5),
        }
        color_items = list(colors.items())
        color_index = np.random.choice(len(color_items))
        self.color_name, self.color_value = color_items[color_index]

        half_size = [0.035, 0.065, 0.0005]
        self.target = create_box(
            scene=self,
            pose=target_pose,
            half_size=half_size,
            color=self.color_value,
            name="box",
            is_static=True,
        )

        self.add_prohibit_area(self.target, padding=0.05)
        
        # 设置 Target Pose
        self.target_pose = self.target.get_pose().p.tolist() + [0, 0, 0, 1]       
        print(f"   -> [Context-Aware] mouse_pose at {mouse_pose.p}, target_pose at {target_pose.p}")


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开，取决于你的 robot 定义
        # print(f"\nLeft Right Gripper Init Val: {self.robot.get_left_gripper_val()}, {self.robot.get_right_gripper_val()}")
        self.together_open_gripper(save_freq=None)
        # print(f"Left Right Gripper Init Val: {self.robot.get_left_gripper_val()}, {self.robot.get_right_gripper_val()}\n")
        # Determine which arm to use based on mouse position (right if on right side, left otherwise)
        arm_tag = ArmTag("right" if self.mouse.get_pose().p[0] > 0 else "left")

        # Grasp the mouse with the selected arm
        self.move(self.grasp_actor(self.mouse, arm_tag=arm_tag, pre_grasp_dis=0.1))

        # Lift the mouse upward by 0.1 meters in z-direction
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1))

        # Place the mouse at the target location with alignment constraint
        self.move(
            self.place_actor(
                self.mouse,
                arm_tag=arm_tag,
                target_pose=self.target_pose,
                constrain="align",
                pre_dis=0.07,
                dis=0.005,
            ))

        # Record information about the objects and arm used in the task
        self.info["info"] = {
            "{A}": f"047_mouse/base{self.mouse_id}",
            "{B}": f"{self.color_name}",
            "{a}": str(arm_tag),
        }
        return self.info

    def check_success(self):
        mouse_pose = self.mouse.get_pose().p
        mouse_qpose = np.abs(self.mouse.get_pose().q)
        target_pos = self.target.get_pose().p
        eps1 = 0.015
        eps2 = 0.012

        return (np.all(abs(mouse_pose[:2] - target_pos[:2]) < np.array([eps1, eps2]))
                and (np.abs(mouse_qpose[2] * mouse_qpose[3] - 0.49) < eps1
                     or np.abs(mouse_qpose[0] * mouse_qpose[1] - 0.49) < eps1) and self.robot.is_left_gripper_open()
                and self.robot.is_right_gripper_open())
