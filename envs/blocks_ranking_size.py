from ._base_task import Base_Task
from .utils import *
import sapien, sys, os, math
import numpy as np

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class blocks_ranking_size(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)


    def load_actors(self):
        # ==============================================================================
        # 1. Define Block Properties (Random Sizes & Colors)
        # ==============================================================================
        # Generate distinct colors
        color_lst = [(np.random.random(), np.random.random(), np.random.random()) for _ in range(3)]
        
        # Generate specific sizes as per your original logic
        halfsize_lst = [
            np.random.uniform(0.03, 0.033),
            np.random.uniform(0.024, 0.027),
            np.random.uniform(0.018, 0.021),
        ]
        
        block_names = ['block1', 'block2', 'block3']

        # ==============================================================================
        # 2. Spawn 3 Blocks Sequentially (Context-Aware)
        # ==============================================================================
        for i in range(3):
            # 2.1 Choose Side (Explicitly avoid center gap if needed)
            # The original code rejected abs(x) < 0.05. We do this efficiently:
            if np.random.rand() < 0.5:
                current_xlim = [-0.28, -0.06] # Left
            else:
                current_xlim = [0.06, 0.28]   # Right

            # 2.2 Get Safe Pose
            # This checks collision with: Microwave, Skillet, Hammer, AND previous blocks (0..i-1)
            pose = get_random_safe_pose(
                self,
                xlim=current_xlim,
                ylim=[-0.08, 0.05],
                zlim=[0.741 + halfsize_lst[i]], # Use the specific Z height for this size
                qpos=[1, 0, 0, 0],
                rotate_rand=True,
                rotate_lim=[0, 0, 0.75],
                padding=0.08 # Use liberal padding (size ~0.03 + 0.05 buffer)
            )

            # 2.3 Create Actor
            block = create_box(
                self,
                pose=pose,
                half_size=(halfsize_lst[i], halfsize_lst[i], halfsize_lst[i]),
                color=color_lst[i],
                name="box",
            )
            
            # 2.4 Assign to self.block1, self.block2, etc.
            setattr(self, block_names[i], block)

            # 2.5 Register as Obstacle IMMEDIATELY
            # Crucial: This ensures the NEXT block in the loop avoids THIS one.
            self.add_prohibit_area(block, padding=0.05)

        # ==============================================================================
        # 3. Set Targets
        # ==============================================================================
        # Reserve the target area so future tasks don't spawn things there
        self.prohibited_area.append([-0.27, -0.22, 0.27, -0.12])

        y_pose = np.random.uniform(-0.2, -0.1)
        z_target = 0.74 + self.table_z_bias

        # Define target poses (Left, Center, Right)
        # Note: I slightly adjusted the x-ranges to ensure they are distinct
        self.block1_target_pose = [np.random.uniform(-0.1, -0.09), y_pose, z_target] + [0, 1, 0, 0]
        self.block2_target_pose = [np.random.uniform(0.01, 0.02),  y_pose, z_target] + [0, 1, 0, 0]
        self.block3_target_pose = [np.random.uniform(0.08, 0.09),  y_pose, z_target] + [0, 1, 0, 0]


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开，取决于你的 robot 定义
        self.together_open_gripper(save_freq=None)

        # Initialize last gripper state
        self.last_gripper = None

        # Pick and place blocks in reverse order (3, 2, 1)
        arm_tag3 = self.pick_and_place_block(self.block3, self.block3_target_pose)
        arm_tag2 = self.pick_and_place_block(self.block2, self.block2_target_pose)
        arm_tag1 = self.pick_and_place_block(self.block1, self.block1_target_pose)

        self.info["info"] = {
            "{A}": "large block",
            "{B}": "medium block",
            "{C}": "small block",
            "{a}": arm_tag1,
            "{b}": arm_tag2,
            "{c}": arm_tag3,
        }
        return self.info

    def pick_and_place_block(self, block, target_pose=None):
        block_pose = block.get_pose().p
        arm_tag = ArmTag("left" if block_pose[0] < 0 else "right")

        if self.last_gripper is not None and (self.last_gripper != arm_tag):
            self.move(
                self.grasp_actor(block, arm_tag=arm_tag, pre_grasp_dis=0.09),  # arm_tag
                self.back_to_origin(arm_tag=arm_tag.opposite),  # arm_tag.opposite
            )
        else:
            self.move(self.grasp_actor(block, arm_tag=arm_tag, pre_grasp_dis=0.09))  # arm_tag

        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.07))  # arm_tag

        self.move(
            self.place_actor(
                block,
                target_pose=target_pose,
                arm_tag=arm_tag,
                functional_point_id=0,
                pre_dis=0.09,
                dis=0.02,
                constrain="align",
            ))
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.07, move_axis="arm"))  # arm_tag

        self.last_gripper = arm_tag
        return str(arm_tag)

    def check_success(self):
        block1_pose = self.block1.get_pose().p
        block2_pose = self.block2.get_pose().p
        block3_pose = self.block3.get_pose().p

        eps = [0.13, 0.03]

        return (np.all(abs(block1_pose[:2] - block2_pose[:2]) < eps)
                and np.all(abs(block2_pose[:2] - block3_pose[:2]) < eps) and block1_pose[0] < block2_pose[0]
                and block2_pose[0] < block3_pose[0] and self.is_left_gripper_open() and self.is_right_gripper_open())
