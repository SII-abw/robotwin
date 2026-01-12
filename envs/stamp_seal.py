from ._base_task import Base_Task
from .utils import *
import sapien
import math
from ._GLOBAL_CONFIGS import *
from copy import deepcopy
import time, sys, os
import numpy as np

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class stamp_seal(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)


    def load_actors(self):
        # ==============================================================================
        # 1. Place Seal (Context-Aware)
        # ==============================================================================
        self.seal_id = np.random.choice([0, 2, 3, 4, 6])

        # Constraint: Avoid center (abs(x) < 0.05).
        # We explicitly pick Left (<-0.05) or Right (>0.05).
        if np.random.rand() < 0.5:
            seal_xlim = [-0.25, -0.05] # Left
        else:
            seal_xlim = [0.05, 0.25]   # Right

        
        # Checks against Microwave, Skillet, etc.
        seal_pose = get_random_safe_pose(
            self,
            xlim=seal_xlim,
            ylim=[-0.05, 0.05],
            qpos=[0.5, 0.5, 0.5, 0.5], # Original orientation
            rotate_rand=False,
            padding=0.06               # Seal radius
        )

        self.seal = create_actor(
            self,
            pose=seal_pose,
            modelname="100_seal",
            convex=True,
            model_id=self.seal_id,
        )
        self.seal.set_mass(0.05)

        # Register Seal immediately
        # We use a padding of 0.06 here for the object itself
        self.add_prohibit_area(self.seal, padding=0.06)

        # ==============================================================================
        # 2. Place Target Pad (Same Side, Safe Distance)
        # ==============================================================================
        # We stay on the same side as the seal.
        # Original code wanted distance > 0.1.
        # Current Seal Padding: 0.06.
        # If we request Target Padding: 0.08.
        # Total distance guaranteed: 0.06 + 0.08 = 0.14m > 0.1m.
        target_pose = get_random_safe_pose(
            self,
            xlim=seal_xlim,      # Same side
            ylim=[-0.05, 0.1],   # Slightly larger range
            qpos=[1, 0, 0, 0],
            rotate_rand=False,
            padding=0.08         # Large padding guarantees separation
        )

        colors = {
            "Red": (1, 0, 0), "Green": (0, 1, 0), "Blue": (0, 0, 1),
            "Yellow": (1, 1, 0), "Cyan": (0, 1, 1), "Magenta": (1, 0, 1),
            "Black": (0, 0, 0), "Gray": (0.5, 0.5, 0.5), "Orange": (1, 0.5, 0),
            "Purple": (0.5, 0, 0.5), "Brown": (0.65, 0.4, 0.16), "Pink": (1, 0.75, 0.8),
            "Lime": (0.5, 1, 0), "Olive": (0.5, 0.5, 0), "Teal": (0, 0.5, 0.5),
            "Maroon": (0.5, 0, 0), "Navy": (0, 0, 0.5), "Coral": (1, 0.5, 0.31),
            "Turquoise": (0.25, 0.88, 0.82), "Indigo": (0.29, 0, 0.51),
            "Beige": (0.96, 0.91, 0.81), "Tan": (0.82, 0.71, 0.55),
            "Silver": (0.75, 0.75, 0.75),
        }
        color_items = list(colors.items())
        idx = np.random.choice(len(color_items))
        self.color_name, self.color_value = color_items[idx]

        half_size = [0.035, 0.035, 0.0005]
        
        self.target = create_visual_box(
            scene=self,
            pose=target_pose,
            half_size=half_size,
            color=self.color_value,
            name="box",
        )

        self.add_prohibit_area(self.target, padding=0.05)

    
    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开
        self.together_open_gripper(save_freq=None)

        # Determine which arm to use based on seal's position (right if on positive x-axis, else left)
        arm_tag = ArmTag("right" if self.seal.get_pose().p[0] > 0 else "left")

        # Grasp the seal with specified arm, with pre-grasp distance of 0.1
        self.move(self.grasp_actor(self.seal, arm_tag=arm_tag, pre_grasp_dis=0.1, contact_point_id=[4, 5, 6, 7]))

        # Lift the seal up by 0.05 units in z-direction
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.05))

        # Place the seal on the target pose with auto constraint and pre-placement distance of 0.1
        self.move(
            self.place_actor(
                self.seal,
                arm_tag=arm_tag,
                target_pose=self.target.get_pose(),
                pre_dis=0.1,
                constrain="auto",
            ))

        # Update info dictionary with seal ID, color name and used arm tag
        self.info["info"] = {
            "{A}": f"100_seal/base{self.seal_id}",
            "{B}": f"{self.color_name}",
            "{a}": str(arm_tag),
        }
        return self.info

    def check_success(self):
        seal_pose = self.seal.get_pose().p
        target_pos = self.target.get_pose().p
        eps1 = 0.01

        return (np.all(abs(seal_pose[:2] - target_pos[:2]) < np.array([eps1, eps1]))
                and self.robot.is_left_gripper_open() and self.robot.is_right_gripper_open())
