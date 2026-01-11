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


class place_cans_plasticbox(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)

    
    def load_actors(self):
        # ==============================================================================
        # 1. Place Plastic Box (Center Target)
        # ==============================================================================
        self.plasticbox_id = np.random.choice([3, 5])

        # Original constraint was strict [-0.0, 0.0]. 
        # We relax it slightly to [-0.01, 0.01] to allow the safety check 
        # a tiny bit of flexibility if exact 0.0 is numerically "occupied".
        box_pose = get_random_safe_pose(
            self,
            xlim=[-0.01, 0.01],    # Center
            ylim=[-0.15, -0.1],    # Front-ish
            qpos=[0.5, 0.5, 0.5, 0.5], # Original orientation
            rotate_rand=True,      # Original was True
            rotate_lim=[0, 0, 0],  # Original was [0,0,0] (effectively no extra rotation)
            padding=0.12           # Box is approx 20cm wide
        )

        self.plasticbox = create_actor(
            self,
            pose=box_pose,
            modelname="062_plasticbox",
            model_id=self.plasticbox_id,
            convex=True,
        )
        self.plasticbox.set_mass(0.05)

        self.add_prohibit_area(self.plasticbox, padding=0.05)

        # ==============================================================================
        # 2. Place Object 1 (Left Can)
        # ==============================================================================
        self.object1_id = np.random.choice([0, 1, 2, 3, 5, 6])

        # Left Side Constraint: [-0.25, -0.15]
        pose_1 = get_random_safe_pose(
            self,
            xlim=[-0.25, -0.15],
            ylim=[-0.15, -0.07],
            qpos=[0.5, 0.5, 0.5, 0.5],
            rotate_rand=True,
            rotate_lim=[0, 0, 0],
            padding=0.06 # Can radius + buffer
        )

        self.object1 = create_actor(
            self,
            pose=pose_1,
            modelname="071_can",
            model_id=self.object1_id,
            convex=True,
        )
        self.object1.set_mass(0.05)
        
        # Register Object 1
        self.add_prohibit_area(self.object1, padding=0.05)

        # ==============================================================================
        # 3. Place Object 2 (Right Can)
        # ==============================================================================
        self.object2_id = np.random.choice([0, 1, 2, 3, 5, 6])

        # Right Side Constraint: [0.15, 0.25]
        pose_2 = get_random_safe_pose(
            self,
            xlim=[0.15, 0.25],
            ylim=[-0.15, -0.07],
            qpos=[0.5, 0.5, 0.5, 0.5],
            rotate_rand=True,
            rotate_lim=[0, 0, 0],
            padding=0.06
        )

        self.object2 = create_actor(
            self,
            pose=pose_2,
            modelname="071_can",
            model_id=self.object2_id,
            convex=True,
        )
        self.object2.set_mass(0.05)

        self.add_prohibit_area(self.object2, padding=0.05)


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开
        self.together_open_gripper(save_freq=None)

        arm_tag_left = ArmTag("left")
        arm_tag_right = ArmTag("right")

        # Grasp both objects with dual arms
        self.move(
            self.grasp_actor(self.object1, arm_tag=arm_tag_left, pre_grasp_dis=0.1),
            self.grasp_actor(self.object2, arm_tag=arm_tag_right, pre_grasp_dis=0.1),
        )

        # Lift up both arms after grasping
        self.move(
            self.move_by_displacement(arm_tag=arm_tag_left, z=0.2),
            self.move_by_displacement(arm_tag=arm_tag_right, z=0.2),
        )

        # Place left object into plastic box at target point 1
        self.move(
            self.place_actor(
                self.object1,
                arm_tag=arm_tag_left,
                target_pose=self.plasticbox.get_functional_point(1),
                constrain="free",
                pre_dis=0.1,
            ))

        self.move(self.move_by_displacement(arm_tag=arm_tag_left, z=0.08))

        # Left arm moves back to origin while right arm places object into plastic box at target point 0
        self.move(
            self.back_to_origin(arm_tag=arm_tag_left),
            self.place_actor(
                self.object2,
                arm_tag=arm_tag_right,
                target_pose=self.plasticbox.get_functional_point(0),
                constrain="free",
                pre_dis=0.1,
            ),
        )

        self.move(self.move_by_displacement(arm_tag=arm_tag_right, z=0.08))
        # Right arm moves back to original position
        self.move(self.back_to_origin(arm_tag=arm_tag_right))

        self.info["info"] = {
            "{A}": f"071_can/base{self.object1_id}",
            "{B}": f"062_plasticbox/base{self.plasticbox_id}",
            "{C}": f"071_can/base{self.object2_id}",
        }
        return self.info

    def check_success(self):
        dis1 = np.linalg.norm(self.plasticbox.get_pose().p[0:2] - self.object1.get_pose().p[0:2])
        dis2 = np.linalg.norm(self.plasticbox.get_pose().p[0:2] - self.object2.get_pose().p[0:2])
        threshold = 0.1
        return dis1 < threshold and dis2 < threshold
