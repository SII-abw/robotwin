from ._base_task import Base_Task
from .utils import *
import sapien
import math, sys, os
from copy import deepcopy
import numpy as np

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class place_fan(Base_Task):

    def setup_demo(self, is_test=False, **kwargs):
        super()._init_task_env_(**kwargs)

    def load_actors(self):
        # ==============================================================================
        # 1. Place Fan (Center Work Area)
        # ==============================================================================
        self.fan_id = np.random.choice([4, 5])

        # Original constraint: xlim=[-0.1, 0.1]. Center placement.
        fan_pose = get_random_safe_pose(
            self,
            xlim=[-0.1, 0.1],
            ylim=[-0.15, -0.05],
            qpos=[0.0, 0.0, 0.707, 0.707], # Original orientation
            rotate_rand=True,
            rotate_lim=[0, 2 * np.pi, 0],  # Full rotation
            padding=0.15                   # Fan head is wide, requires padding
        )

        self.fan = create_actor(
            self,
            pose=fan_pose,
            modelname="099_fan",
            model_id=self.fan_id,
            convex=True,
        )
        self.fan.set_mass(0.01)

        self.add_prohibit_area(self.fan, padding=0.05)

        # ==============================================================================
        # 2. Place Target Pad (Side Placement)
        # ==============================================================================
        # If Fan is on Right (>0), Pad goes further Right ([0.15, 0.25]).
        # If Fan is on Left (<0), Pad goes further Left ([-0.25, -0.15]).
        # This prevents the "target" from being underneath the fan initially.
        if fan_pose.p[0] > 0:
            pad_xlim = [0.15, 0.25]
        else:
            pad_xlim = [-0.25, -0.15]

        pad_pose = get_random_safe_pose(
            self,
            xlim=pad_xlim,
            ylim=[-0.15, -0.05],
            qpos=[0.5, 0.5, 0.5, 0.5], # Default safe orientation
            rotate_rand=False,         # Pads usually don't need rotation
            padding=0.08               # Pad size + buffer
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

        self.pad = create_box(
            self, # Use self for wrapper consistency
            pose=pad_pose,
            half_size=(0.05, 0.05, 0.001),
            color=self.color_value,
            name="box",
        )
        self.pad.set_mass(1)

        # ==============================================================================
        # 3. Finalize & Register
        # ==============================================================================
        # Define safety zone around the pad
        p_pos = pad_pose.p
        self.prohibited_area.append([
            p_pos[0] - 0.15, p_pos[1] - 0.15,
            p_pos[0] + 0.15, p_pos[1] + 0.15,
        ])
        
        # Set Target Pose (Pad position + Flat orientation)
        target_p = self.pad.get_pose().p
        self.target_pose = target_p.tolist() + [1, 0, 0, 0]


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开
        self.together_open_gripper(save_freq=None)

        # Determine which arm is closer to the object based on x-coordinate of the fan's position
        arm_tag = ArmTag("right" if self.fan.get_pose().p[0] > 0 else "left")

        # Grasp the fan with the selected arm
        self.move(self.grasp_actor(self.fan, arm_tag=arm_tag, pre_grasp_dis=0.05))
        # Lift the fan slightly after grasping
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.05))

        # Place the fan onto the pad with alignment constraint along specified axes
        self.move(
            self.place_actor(
                self.fan,
                arm_tag=arm_tag,
                target_pose=self.target_pose,
                constrain="align",
                pre_dis=0.04,
                dis=0.005,
            ))

        self.info["info"] = {
            "{A}": f"099_fan/base{self.fan_id}",
            "{B}": self.color_name,
            "{a}": str(arm_tag),
        }
        return self.info

    def check_success(self):
        fan_qpose = self.fan.get_pose().q

        if fan_qpose[0] < 0:
            fan_qpose *= -1

        target_qpose = np.array([0.707, 0.707, 0.0, 0.0])
        eps = np.array([0.05, 0.05, 0.05, 0.05])

        return (np.all(abs(fan_qpose - target_qpose) < eps[-4:]) and self.robot.is_left_gripper_open()
                and self.robot.is_right_gripper_open())
