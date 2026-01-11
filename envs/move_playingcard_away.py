from ._base_task import Base_Task
from .utils import *
import sapien
import math,  sys, os
from ._GLOBAL_CONFIGS import *
from copy import deepcopy

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class move_playingcard_away(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)

    def load_actors(self):
        # ==============================================================================
        # 1. Place Playing Cards (Context-Aware)
        # ==============================================================================
        self.playingcards_id = np.random.choice([0, 1, 2])

        # Constraint: Avoid center (abs(x) < 0.05)
        # We explicitly pick a side (Left or Right) within the narrow [-0.1, 0.1] range
        if np.random.rand() < 0.5:
            card_xlim = [-0.1, -0.05] # Left slice
        else:
            card_xlim = [0.05, 0.1]   # Right slice

        # Checks against Microwave, Skillet, etc.
        card_pose = get_random_safe_pose(
            self,
            xlim=card_xlim,
            ylim=[-0.2, 0.05],
            qpos=[0.5, 0.5, 0.5, 0.5], # Original base orientation
            rotate_rand=True,
            rotate_lim=[0, 3.14, 0],   # Full Z rotation
            padding=0.06               # Padding for the card object
        )

        self.playingcards = create_actor(
            self,
            pose=card_pose,
            modelname="081_playingcards",
            model_id=self.playingcards_id,
            convex=True,
        )

        # ==============================================================================
        # 2. Register Prohibited Areas
        # ==============================================================================
        # Original code reserved a MASSIVE area [-100, 100] in the front.
        # This prevents any future tasks from placing objects in the front workspace.
        self.prohibited_area.append([-100, -0.3, 100, 0.1])
        
        self.add_prohibit_area(self.playingcards, padding=0.05)

        self.target_pose = self.playingcards.get_pose()


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开，取决于你的 robot 定义
        self.together_open_gripper(save_freq=None)

        # Determine which arm to use based on playing cards position
        arm_tag = ArmTag("right" if self.playingcards.get_pose().p[0] > 0 else "left")

        # Grasp the playing cards with specified arm
        self.move(self.grasp_actor(self.playingcards, arm_tag=arm_tag, pre_grasp_dis=0.1, grasp_dis=0.01))
        # Move the playing cards horizontally (right if right arm, left if left arm)
        self.move(self.move_by_displacement(arm_tag, x=0.3 if arm_tag == "right" else -0.3))
        # Open gripper to release the playing cards
        self.move(self.open_gripper(arm_tag))

        self.info["info"] = {
            "{A}": f"081_playingcards/base{self.playingcards_id}",
            "{a}": str(arm_tag),
        }
        return self.info

    def check_success(self):
        playingcards_pose = self.playingcards.get_pose().p
        edge_x = 0.23

        return (np.all(abs(playingcards_pose[0]) > abs(edge_x)) and self.robot.is_left_gripper_open()
                and self.robot.is_right_gripper_open())
