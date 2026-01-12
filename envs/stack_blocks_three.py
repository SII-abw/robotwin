from ._base_task import Base_Task
from .utils import *
import sapien
import math, sys, os

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class stack_blocks_three(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)

    def load_actors(self):
        # ==============================================================================
        # 1. Define & Protect Stacking Target Zone
        # ==============================================================================
        # The goal is to stack blocks at roughly [0, -0.13].
        # We must prohibit this area first so no blocks spawn here.
        # Original logic prohibited: abs(x) < 0.05 AND distance to [0, -0.1] < 0.0225.
        
        target_center = [0, -0.13]
        self.prohibited_area.append([
            target_center[0] - 0.06, target_center[1] - 0.06,
            target_center[0] + 0.06, target_center[1] + 0.06
        ])
        
        # Also explicitly add the target zone definition requested by original code
        # (This is likely used by the reward function or success check)
        self.prohibited_area.append([-0.04, -0.13, 0.04, -0.05])

        # ==============================================================================
        # 2. Place 3 Blocks (Iterative Safety)
        # ==============================================================================
        self.block_half_size = 0.025
        block_colors = [(1, 0, 0), (0, 1, 0), (0, 0, 1)] # Red, Green, Blue
        self.blocks = []

        for i, color in enumerate(block_colors):
            # Constraint: Avoid center stripe (abs(x) < 0.05).
            # We randomly pick Left or Right side for each block.
            if np.random.rand() < 0.5:
                # Left side
                block_xlim = [-0.28, -0.06]
            else:
                # Right side
                block_xlim = [0.06, 0.28]

            # Checks against Microwave, Skillet, Target Zone, and Previous Blocks
            block_pose = get_random_safe_pose(
                self,
                xlim=block_xlim,
                ylim=[-0.08, 0.05],
                zlim=[0.741 + self.block_half_size], # Exact Z as per original
                qpos=[1, 0, 0, 0],
                rotate_rand=True,
                rotate_lim=[0, 0, 0.75],
                padding=0.06 # Block size + buffer
            )

            block = create_box(
                scene=self,
                pose=block_pose,
                half_size=(self.block_half_size, self.block_half_size, self.block_half_size),
                color=color,
                name="box",
            )
            
            if i == 0: self.block1 = block
            elif i == 1: self.block2 = block
            elif i == 2: self.block3 = block
            self.blocks.append(block)

            # CRITICAL: Register this block immediately so the next iteration 
            # knows it exists and avoids overlapping it.
            self.add_prohibit_area(block, padding=0.05)

        # ==============================================================================
        # 3. Finalize
        # ==============================================================================
        # Safe access to table_z_bias
        z_bias = getattr(self, 'table_z_bias', 0)
        self.block1_target_pose = [0, -0.13, 0.75 + z_bias, 0, 1, 0, 0]


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开
        self.together_open_gripper(save_freq=None)

        # Initialize tracking variables for last used gripper and actor
        self.last_gripper = None
        self.last_actor = None

        # Pick and place the first block (red) and get which arm was used
        arm_tag1 = self.pick_and_place_block(self.block1)
        # Pick and place the second block (green) and get which arm was used
        arm_tag2 = self.pick_and_place_block(self.block2)
        # Pick and place the third block (blue) and get which arm was used
        arm_tag3 = self.pick_and_place_block(self.block3)

        # Store information about the blocks and which arms were used
        self.info["info"] = {
            "{A}": "red block",
            "{B}": "green block",
            "{C}": "blue block",
            "{a}": str(arm_tag1),
            "{b}": str(arm_tag2),
            "{c}": str(arm_tag3),
        }
        return self.info

    def pick_and_place_block(self, block: Actor):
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

        if self.last_actor is None:
            target_pose = [0, -0.13, 0.75 + self.table_z_bias, 0, 1, 0, 0]
        else:
            target_pose = self.last_actor.get_functional_point(1)

        self.move(
            self.place_actor(
                block,
                target_pose=target_pose,
                arm_tag=arm_tag,
                functional_point_id=0,
                pre_dis=0.05,
                dis=0.,
                pre_dis_axis="fp",
            ))
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.07))  # arm_tag

        self.last_gripper = arm_tag
        self.last_actor = block
        return str(arm_tag)

    def check_success(self):
        block1_pose = self.block1.get_pose().p
        block2_pose = self.block2.get_pose().p
        block3_pose = self.block3.get_pose().p
        eps = [0.025, 0.025, 0.012]

        return (np.all(abs(block2_pose - np.array(block1_pose[:2].tolist() + [block1_pose[2] + 0.05])) < eps)
                and np.all(abs(block3_pose - np.array(block2_pose[:2].tolist() + [block2_pose[2] + 0.05])) < eps)
                and self.is_left_gripper_open() and self.is_right_gripper_open())
