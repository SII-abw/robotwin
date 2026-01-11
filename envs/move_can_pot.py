from ._base_task import Base_Task
from .utils import *
import sapien
import math, sys, os
from copy import deepcopy

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class move_can_pot(Base_Task):

    def setup_demo(self, is_test=False, **kwargs):
        super()._init_task_env_(**kwargs)

    def load_actors(self):
        # ==============================================================================
        # 1. Place Kitchen Pot (The Recipient)
        # ==============================================================================
        self.pot_id = np.random.randint(0, 7)
        
        # Place Pot safely near the center (but checking for collisions)
        # We allow a small deviation [-0.05, 0.05]
        pot_pose = get_random_safe_pose(
            self,
            xlim=[-0.05, 0.05],
            ylim=[-0.05, 0.05],
            qpos=[0, 0, 0, 1],
            rotate_rand=True,
            rotate_lim=[0, 0, np.pi / 8],
            padding=0.15 # Pot is wide
        )
        
        self.pot = create_actor(
            self,
            pose=pot_pose,
            modelname="060_kitchenpot",
            model_id=self.pot_id,
            convex=True,
        )
        
        # Register Pot
        self.add_prohibit_area(self.pot, padding=0.03)
        self.orig_z = pot_pose.p[2]

        # ==============================================================================
        # 2. Place Sauce Can (The Tool)
        # ==============================================================================
        id_list = [0, 2, 4, 5, 6]
        self.can_id = np.random.choice(id_list)

        # Constraint: Distance > 0.3m (0.09 squared) AND |x| > 0.2
        # We ensure this by picking the side OPPOSITE to the pot, or far out.
        # If Pot is roughly at 0, Can needs to be < -0.3 or > 0.3
        
        if pot_pose.p[0] >= 0:
            # Pot is slightly right or center -> Place Can Far Left
            can_xlim = [-0.38, -0.31]
        else:
            # Pot is slightly left -> Place Can Far Right
            can_xlim = [0.31, 0.38]

        can_pose = get_random_safe_pose(
            self,
            xlim=can_xlim,
            ylim=[0.05, 0.15], # User's original Y constraint
            qpos=[0.5, 0.5, 0.5, 0.5],
            rotate_rand=True,
            rotate_lim=[0, np.pi / 4, 0],
            padding=0.08 # Can size
        )

        self.can = create_actor(
            self,
            pose=can_pose,
            modelname="105_sauce-can",
            model_id=self.can_id,
            convex=True,
        )
        
        self.add_prohibit_area(self.can, padding=0.05)

        # ==============================================================================
        # 3. Setup Task Logic (Arm Tags & Targets)
        # ==============================================================================
        # Determine arm based on Can's X position
        self.arm_tag = ArmTag("right" if can_pose.p[0] > 0 else "left")

        pot_x, pot_y = pot_pose.p[0], pot_pose.p[1]

        # Define protected area for arm trajectory
        if self.arm_tag == "left":
            self.prohibited_area.append([pot_x - 0.15, pot_y - 0.1, pot_x, pot_y + 0.1])
        else:
            self.prohibited_area.append([pot_x, pot_y - 0.1, pot_x + 0.15, pot_y + 0.1])

        # Calculate Target Pose for pouring relative to the Pot
        # If Left Arm, target is to the Left of Pot, etc.
        offset = 0.18
        target_x = pot_x - offset if self.arm_tag == "left" else pot_x + offset
        
        self.target_pose = sapien.Pose(
            [target_x, pot_y, 0.741 + self.table_z_bias],
            pot_pose.q
        )
        

    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开，取决于你的 robot 定义
        self.together_open_gripper(save_freq=None)

        arm_tag = self.arm_tag
        # Grasp the can with specified pre-grasp distance
        self.move(self.grasp_actor(self.can, arm_tag=arm_tag, pre_grasp_dis=0.05))
        # Move the can backward and upward
        self.move(self.move_by_displacement(arm_tag, y=-0.1, z=0.1))

        # Place the can near the pot at calculated target pose
        self.move(self.place_actor(
            self.can,
            target_pose=self.target_pose,
            arm_tag=arm_tag,
            pre_dis=0.05,
            dis=0.0,
        ))

        self.info["info"] = {
            "{A}": f"060_kitchenpot/base{self.pot_id}",
            "{B}": f"105_sauce-can/base{self.can_id}",
            "{a}": str(arm_tag),
        }
        return self.info

    def check_success(self):
        pot_pose = self.pot.get_pose().p
        can_pose = self.can.get_pose().p
        can_pose_rpy = t3d.euler.quat2euler(self.can.get_pose().q)
        x_rotate = can_pose_rpy[0] * 180 / np.pi
        y_rotate = can_pose_rpy[1] * 180 / np.pi
        eps = [0.2, 0.035, 15, 15]
        dis = (pot_pose[0] - can_pose[0] if self.arm_tag == "left" else can_pose[0] - pot_pose[0])
        check = True if dis > 0 else False
        return (np.all([
            abs(dis),
            np.abs(pot_pose[1] - can_pose[1]),
            abs(x_rotate - 90),
            abs(y_rotate),
        ] < eps) and check and can_pose[2] <= self.orig_z + 0.001 and self.robot.is_left_gripper_open()
                and self.robot.is_right_gripper_open())
