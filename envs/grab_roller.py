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


class grab_roller(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)


    def load_actors(self):
        ori_qpos = [[0.5, 0.5, 0.5, 0.5], [0.5, 0.5, 0.5, 0.5], [0, 0, 0.707, 0.707]]
        self.model_id = np.random.choice([0, 2])
        
        # Pick the correct orientation for the chosen model ID
        base_qpos = ori_qpos[self.model_id]


        # The xlim=[-0.15, 0.15] targets the CENTER of the table.
        # This is safe because Task 2 (Bread/Skillet) placed items at x > 0.2 and x < -0.2.
        # We use get_random_safe_pose just to be sure we don't hit the Microwave.        
        roller_pose = get_random_safe_pose(
            self,
            xlim=[-0.15, 0.15],     # Target the central gap
            ylim=[-0.25, -0.05],    # Close to user
            qpos=base_qpos,
            rotate_rand=True,
            rotate_lim=[0, 0.8, 0], # Original rotation logic
            padding=0.1             # Roller is cylindrical, approx 10cm padding
        )

        self.roller = create_actor(
            self,
            pose=roller_pose,
            modelname="102_roller",
            model_id=self.model_id,
            convex=True,
        )

        self.add_prohibit_area(self.roller, padding=0.05)


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开，取决于你的 robot 定义
        self.together_open_gripper(save_freq=None)

        # Initialize arm tags for left and right arms
        left_arm_tag = ArmTag("left")
        right_arm_tag = ArmTag("right")

        # Grasp the roller with both arms simultaneously at different contact points
        self.move(
            self.grasp_actor(self.roller, left_arm_tag, pre_grasp_dis=0.08, contact_point_id=0),
            self.grasp_actor(self.roller, right_arm_tag, pre_grasp_dis=0.08, contact_point_id=1),
        )

        # Lift the roller to height 0.85 by moving both arms upward simultaneously
        self.move(
            self.move_by_displacement(left_arm_tag, z=0.85 - self.roller.get_pose().p[2]),
            self.move_by_displacement(right_arm_tag, z=0.85 - self.roller.get_pose().p[2]),
        )

        # Record information about the roller in the info dictionary
        self.info["info"] = {"{A}": f"102_roller/base{self.model_id}"}
        return self.info

    def check_success(self):
        roller_pose = self.roller.get_pose().p
        return (self.is_left_gripper_close() and self.is_right_gripper_close() and roller_pose[2] > 0.8)
