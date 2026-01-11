from copy import deepcopy
from ._base_task import Base_Task
from .utils import *
import sapien
import math, sys, os

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose



class click_bell(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)


    def load_actors(self):
        # ==============================================================================
        # 1. Place Bell (Context-Aware)
        # ==============================================================================
        self.bell_id = np.random.choice([0, 1])

        # Constraint: Avoid the center gap (abs(x) < 0.05)
        # We explicitly pick a side (Left or Right) to guarantee this efficiently.
        if np.random.rand() < 0.5:
            bell_xlim = [-0.25, -0.05] # Left
        else:
            bell_xlim = [0.05, 0.25]   # Right

        # Get Safe Position
        # Uses 'get_random_safe_pose' to check against Microwave, Skillet, etc.
        bell_pose = get_random_safe_pose(
            self,
            xlim=bell_xlim,
            ylim=[-0.2, 0.0],
            qpos=[0.5, 0.5, 0.5, 0.5], # Standard orientation
            rotate_rand=False,         # Original code didn't rotate randomly, keeping it False
            padding=0.08               # Bell width padding (approx 8cm)
        )

        # Create Actor
        self.bell = create_actor(
            self,
            pose=bell_pose,
            modelname="050_bell",
            model_id=self.bell_id,
            convex=True,
            is_static=True, # Original logic kept it static
        )

        # Register as Obstacle
        self.add_prohibit_area(self.bell, padding=0.05) # 0.07



    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开，取决于你的 robot 定义
        self.together_open_gripper(save_freq=None)


        # Determine which arm to use based on bell's position (right if on positive x-axis, left otherwise)
        arm_tag = ArmTag("right" if self.bell.get_pose().p[0] > 0 else "left")

        # Grasp the bell with specified pre-grasp distance, grasp distance and contact point
        self.move(self.grasp_actor(
            self.bell,
            arm_tag=arm_tag,
            pre_grasp_dis=0.1,
            grasp_dis=0.1,
            contact_point_id=0,
        ))

        # Move the bell downward (negative z-direction)
        self.move(self.move_by_displacement(arm_tag, z=-0.045))

        # Check if the action was successful
        self.check_success()

        # Move the bell upward (positive z-direction)
        self.move(self.move_by_displacement(arm_tag, z=0.045))

        # Check if the action was successful
        self.check_success()

        # Store information about the bell and arm used in the info dictionary
        self.info["info"] = {"{A}": f"050_bell/base{self.bell_id}", "{a}": str(arm_tag)}
        return self.info

    def check_success(self):
        if self.stage_success_tag:
            return True
        bell_pose = self.bell.get_contact_point(0)[:3]
        positions = self.get_gripper_actor_contact_position("050_bell")
        eps = [0.025, 0.025]
        for position in positions:
            if (np.all(np.abs(position[:2] - bell_pose[:2]) < eps) and abs(position[2] - bell_pose[2]) < 0.03):
                self.stage_success_tag = True
                return True
        return False
