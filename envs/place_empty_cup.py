from ._base_task import Base_Task
from .utils import *
import sapien, sys, os
import numpy as np

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class place_empty_cup(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)


    def load_actors(self):
        # ==============================================================================
        # 1. Determine Layout (Left vs Right)
        # ==============================================================================
        # tag 0: Cup Right, Coaster Center-Right
        # tag 1: Cup Left,  Coaster Center-Left
        tag = np.random.randint(0, 2)
        
        if tag == 0:
            cup_xlim = [0.15, 0.3]
            coaster_xlim = [-0.05, 0.1]
        else:
            cup_xlim = [-0.3, -0.15]
            coaster_xlim = [-0.1, 0.05]

        # ==============================================================================
        # 2. Place Cup
        # ==============================================================================
        # Check against Microwave, Skillet, etc.
        cup_pose = get_random_safe_pose(
            self,
            xlim=cup_xlim,
            ylim=[-0.2, 0.05],
            qpos=[0.5, 0.5, 0.5, 0.5], # Original orientation
            rotate_rand=False,
            padding=0.06               # Cup radius
        )

        self.cup = create_actor(
            self,
            pose=cup_pose,
            modelname="021_cup",
            model_id=0,
            convex=True,
        )

        self.add_prohibit_area(self.cup, padding=0.05)

        # ==============================================================================
        # 3. Place Coaster
        # ==============================================================================
        # The x-limits are chosen to be generally close but distinct from the cup.
        # get_random_safe_pose ensures no overlap if the random selection places them too close.
        
        coaster_pose = get_random_safe_pose(
            self,
            xlim=coaster_xlim,
            ylim=[-0.2, 0.05],
            qpos=[0.5, 0.5, 0.5, 0.5],
            rotate_rand=False,
            padding=0.06
        )

        self.coaster = create_actor(
            self, # Use 'self' not 'self.scene' for consistency with wrapper
            pose=coaster_pose,
            modelname="019_coaster",
            model_id=0,
            convex=True,
        )

        self.add_prohibit_area(self.coaster, padding=0.05)

        # ==============================================================================
        # 4. Finalize
        # ==============================================================================
        # Removed self.delay(2) as physics settling is better handled by the executor/wrapper loop
        # and delaying during scene construction can slow down initialization unnecessarily.


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开
        self.together_open_gripper(save_freq=None)

        # Get the current pose of the cup
        cup_pose = self.cup.get_pose().p
        # Determine which arm to use based on cup's x position (right if positive, left if negative)
        arm_tag = ArmTag("right" if cup_pose[0] > 0 else "left")

        # Close the gripper to prepare for grasping
        self.move(self.close_gripper(arm_tag, pos=0.6))
        # Grasp the cup using the selected arm
        self.move(
            self.grasp_actor(
                self.cup,
                arm_tag,
                pre_grasp_dis=0.1,
                contact_point_id=[0, 2][int(arm_tag == "left")],
            ))
        # Lift the cup up by 0.08 meters along z-axis
        self.move(self.move_by_displacement(arm_tag, z=0.08, move_axis="arm"))

        # Get coaster's functional point as target pose
        target_pose = self.coaster.get_functional_point(0)
        # Place the cup onto the coaster
        self.move(self.place_actor(
            self.cup,
            arm_tag,
            target_pose=target_pose,
            functional_point_id=0,
            pre_dis=0.05,
        ))
        # Lift the arm slightly (0.05m) after placing to avoid collision
        self.move(self.move_by_displacement(arm_tag, z=0.05, move_axis="arm"))

        self.info["info"] = {"{A}": "021_cup/base0", "{B}": "019_coaster/base0"}
        return self.info

    def check_success(self):
        # eps = [0.03, 0.03, 0.015]
        eps = 0.035
        cup_pose = self.cup.get_functional_point(0, "pose").p
        coaster_pose = self.coaster.get_functional_point(0, "pose").p
        return (
            # np.all(np.abs(cup_pose - coaster_pose) < eps)
            np.sum(pow(cup_pose[:2] - coaster_pose[:2], 2)) < eps**2 and abs(cup_pose[2] - coaster_pose[2]) < 0.015
            and self.is_left_gripper_open() and self.is_right_gripper_open())
