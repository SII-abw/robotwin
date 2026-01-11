from ._base_task import Base_Task
from .utils import *
import sapien
import math, sys, os
from ._GLOBAL_CONFIGS import *
from copy import deepcopy

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class move_stapler_pad(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)


    def load_actors(self):
        # ==============================================================================
        # 1. Place Stapler (Context-Aware)
        # ==============================================================================
        self.stapler_id = np.random.choice([0, 1, 2, 3, 4, 5, 6])

        # Constraint: Avoid center (abs(x) < 0.05)
        # Efficiently pick a side (Left or Right)
        if np.random.rand() < 0.5:
            stapler_xlim = [-0.25, -0.05] # Left
        else:
            stapler_xlim = [0.05, 0.25]   # Right

        # Checks against Microwave, Skillet, etc.
        stapler_pose = get_random_safe_pose(
            self,
            xlim=stapler_xlim,
            ylim=[-0.2, 0.0],
            qpos=[0.5, 0.5, 0.5, 0.5], # Original orientation
            rotate_rand=True,
            rotate_lim=[0, 3.14, 0],   # Full Z rotation
            padding=0.08               # Stapler size padding
        )

        self.stapler = create_actor(
            self,
            pose=stapler_pose,
            modelname="048_stapler",
            model_id=self.stapler_id,
            convex=True,
        )

        # Register Stapler as Obstacle with generous padding
        # This padding (0.1) creates the "safe distance" bubble for the next step
        self.add_prohibit_area(self.stapler, padding=0.1)

        # ==============================================================================
        # 2. Place Pad (Same Side, Safe Distance)
        # ==============================================================================
        # We use the SAME xlim as the stapler to keep them on the same side.
        
        # Distance Logic:
        # We registered Stapler with padding=0.1.
        # We request Pad with padding=0.15.
        # get_random_safe_pose ensures these areas don't overlap.
        # Therefore, centers will be at least 0.1 + 0.15 = 0.25m apart.
        # This satisfies the original "distance > 0.1" requirement automatically.
        
        pad_pose = get_random_safe_pose(
            self,
            xlim=stapler_xlim,    # Same side
            ylim=[-0.2, 0.0],
            qpos=[1, 0, 0, 0],
            rotate_rand=False,
            padding=0.15          # Large padding for the pad
        )

        colors = {
            "Red": (1, 0, 0), "Green": (0, 1, 0), "Blue": (0, 0, 1),
            "Yellow": (1, 1, 0), "Cyan": (0, 1, 1), "Magenta": (1, 0, 1),
            "Black": (0, 0, 0), "Gray": (0.5, 0.5, 0.5),
        }
        color_items = list(colors.items())
        idx = np.random.choice(len(color_items))
        self.color_name, self.color_value = color_items[idx]

        half_size = [0.055, 0.03, 0.0005]
        
        self.pad = create_box(
            self, # Use 'self' (the env wrapper), consistent with other tasks
            pose=pad_pose,
            half_size=half_size,
            color=self.color_value,
            name="box",
        )

        self.add_prohibit_area(self.pad, padding=0.15)

        # ==============================================================================
        # 3. Set Target Pose
        # ==============================================================================
        # Combine pad position with the required orientation [0.707, 0, 0, 0.707]
        self.pad_pose = self.pad.get_pose().p.tolist() + [0.707, 0, 0, 0.707]


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开，取决于你的 robot 定义
        self.together_open_gripper(save_freq=None)

        # Determine which arm to use based on stapler's position (right if on positive x, left otherwise)
        arm_tag = ArmTag("right" if self.stapler.get_pose().p[0] > 0 else "left")

        # Grasp the stapler with specified arm
        self.move(self.grasp_actor(self.stapler, arm_tag=arm_tag, pre_grasp_dis=0.1))
        # Move the arm upward by 0.1 meters along z-axis
        self.move(self.move_by_displacement(arm_tag, z=0.1, move_axis="arm"))

        # Place the stapler at target pose with alignment constraint
        self.move(
            self.place_actor(
                self.stapler,
                target_pose=self.pad_pose,
                arm_tag=arm_tag,
                pre_dis=0.1,
                dis=0.0,
                constrain="align",
            ))

        self.info["info"] = {
            "{A}": f"048_stapler/base{self.stapler_id}",
            "{B}": self.color_name,
            "{a}": str(arm_tag),
        }
        return self.info

    def check_success(self):
        stapler_pose = self.stapler.get_pose().p
        stapler_qpose = np.abs(self.stapler.get_pose().q)
        target_pos = self.pad.get_pose().p
        eps = [0.02, 0.02, 0.01]
        return (np.all(abs(stapler_pose - target_pos) < np.array(eps))
                and (stapler_qpose.max() - stapler_qpose.min()) < 0.02 and self.robot.is_left_gripper_open()
                and self.robot.is_right_gripper_open())
