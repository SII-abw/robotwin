from ._base_task import Base_Task
from .utils import *
import math, sys, os
import sapien
from ._GLOBAL_CONFIGS import *

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose



class place_dual_shoes(Base_Task):

    def setup_demo(self, is_test=False, **kwags):
        super()._init_task_env_(table_height_bias=-0.1, **kwags)

    def load_actors(self):
        # ==============================================================================
        # 1. Place Shoe Box (Static Center Target)
        # ==============================================================================
        # This is the target container. It is static and placed in the front-center.
        box_pose = sapien.Pose([0, -0.13, 0.74], [0.5, 0.5, -0.5, -0.5])
        
        self.shoe_box = create_actor(
            self,
            pose=box_pose,
            modelname="007_shoe-box",
            convex=True,
            is_static=True,
        )

        self.add_prohibit_area(self.shoe_box, padding=0.05)

        # ==============================================================================
        # 2. Place Left Shoe
        # ==============================================================================
        self.shoe_id = np.random.choice([i for i in range(10)])

        # Original constraint: xlim=[-0.3, -0.2]
        # This is far left, well away from the center box (box is ~width 0.2 at x=0).
        # Safe from collision with the box naturally, but we check anyway.
        
        

        left_shoe_pose = get_random_safe_pose(
            self,
            xlim=[-0.3, -0.2],
            ylim=[-0.1, 0.05],
            zlim=[0.741],
            qpos=[0.707, 0.707, 0, 0], # Original orientation
            rotate_rand=True,
            rotate_lim=[0, 3.14, 0],   # Full rotation allowed
            padding=0.08               # Shoe length/width padding
        )

        self.left_shoe = create_actor(
            self,
            pose=left_shoe_pose,
            modelname="041_shoe",
            convex=True,
            model_id=self.shoe_id,
        )

        self.add_prohibit_area(self.left_shoe, padding=0.02)

        # ==============================================================================
        # 3. Place Right Shoe
        # ==============================================================================
        # Original constraint: xlim=[0.2, 0.3]
        # This is far right.
        right_shoe_pose = get_random_safe_pose(
            self,
            xlim=[0.2, 0.3],
            ylim=[-0.1, 0.05],
            zlim=[0.741],
            qpos=[0.707, 0.707, 0, 0],
            rotate_rand=True,
            rotate_lim=[0, 3.14, 0],
            padding=0.08
        )

        self.right_shoe = create_actor(
            self,
            pose=right_shoe_pose,
            modelname="041_shoe",
            convex=True,
            model_id=self.shoe_id,
        )

        self.add_prohibit_area(self.right_shoe, padding=0.02)
        
        # ==============================================================================
        # 4. Define Prohibited Areas & Waypoints
        # ==============================================================================
        # Reserve the area around the shoe box specifically
        self.prohibited_area.append([-0.15, -0.25, 0.15, 0.01])
        
        self.right_shoe_middle_pose = [0.35, -0.05, 0.79, 0, 1, 0, 0]


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开
        self.together_open_gripper(save_freq=None)

        left_arm_tag = ArmTag("left")
        right_arm_tag = ArmTag("right")
        # Grasp both left and right shoes simultaneously
        self.move(
            self.grasp_actor(self.left_shoe, arm_tag=left_arm_tag, pre_grasp_dis=0.1),
            self.grasp_actor(self.right_shoe, arm_tag=right_arm_tag, pre_grasp_dis=0.1),
        )
        # Lift both shoes up simultaneously
        self.move(
            self.move_by_displacement(left_arm_tag, z=0.15),
            self.move_by_displacement(right_arm_tag, z=0.15),
        )
        # Get target positions for placing shoes in the shoe box
        left_target = self.shoe_box.get_functional_point(0)
        right_target = self.shoe_box.get_functional_point(1)
        # Prepare place actions for both shoes
        left_place_pose = self.place_actor(
            self.left_shoe,
            target_pose=left_target,
            arm_tag=left_arm_tag,
            functional_point_id=0,
            pre_dis=0.07,
            dis=0.02,
            constrain="align",
        )
        right_place_pose = self.place_actor(
            self.right_shoe,
            target_pose=right_target,
            arm_tag=right_arm_tag,
            functional_point_id=0,
            pre_dis=0.07,
            dis=0.02,
            constrain="align",
        )
        # Place left shoe while moving right arm to prepare for placement
        self.move(
            left_place_pose,
            self.move_by_displacement(right_arm_tag, x=0.1, y=-0.05, quat=GRASP_DIRECTION_DIC["top_down"]),
        )
        # Return left arm to origin while placing right shoe
        self.move(self.back_to_origin(left_arm_tag), right_place_pose)

        self.delay(3)

        self.info["info"] = {
            "{A}": f"041_shoe/base{self.shoe_id}",
            "{B}": f"007_shoe-box/base0",
        }
        return self.info

    def check_success(self):
        left_shoe_pose_p = np.array(self.left_shoe.get_pose().p)
        left_shoe_pose_q = np.array(self.left_shoe.get_pose().q)
        right_shoe_pose_p = np.array(self.right_shoe.get_pose().p)
        right_shoe_pose_q = np.array(self.right_shoe.get_pose().q)
        if left_shoe_pose_q[0] < 0:
            left_shoe_pose_q *= -1
        if right_shoe_pose_q[0] < 0:
            right_shoe_pose_q *= -1
        target_pose_p = np.array([0, -0.13])
        target_pose_q = np.array([0.5, 0.5, -0.5, -0.5])
        eps = np.array([0.05, 0.05, 0.07, 0.07, 0.07, 0.07])
        return (np.all(abs(left_shoe_pose_p[:2] - (target_pose_p - [0, 0.04])) < eps[:2])
                and np.all(abs(left_shoe_pose_q - target_pose_q) < eps[-4:])
                and np.all(abs(right_shoe_pose_p[:2] - (target_pose_p + [0, 0.04])) < eps[:2])
                and np.all(abs(right_shoe_pose_q - target_pose_q) < eps[-4:])
                and abs(left_shoe_pose_p[2] - (self.shoe_box.get_pose().p[2] + 0.01)) < 0.03
                and abs(right_shoe_pose_p[2] - (self.shoe_box.get_pose().p[2] + 0.01)) < 0.03
                and self.is_left_gripper_open() and self.is_right_gripper_open())
