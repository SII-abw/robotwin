from ._base_task import Base_Task
from .utils import *
import sapien, sys, os
from copy import deepcopy

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class pick_diverse_bottles(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)

    def load_actors(self):
        # ==============================================================================
        # 1. Place Bottle 1 (Left Side)
        # ==============================================================================
        self.id_list = [i for i in range(20)]
        self.bottle1_id = np.random.choice(self.id_list)
        
        # Original Constraints: Left side ([-0.25, -0.05]), Positive Y ([0.03, 0.23])
        # This keeps it away from the user (back-left)
        bottle1_pose = get_random_safe_pose(
            self,
            xlim=[-0.25, -0.05],
            ylim=[0.03, 0.23],
            qpos=[0.66, 0.66, -0.25, -0.25], # Specific orientation
            rotate_rand=True,
            rotate_lim=[0, 1, 0],
            padding=0.06 # Bottle radius + buffer
        )

        self.bottle1 = create_actor(
            self,
            pose=bottle1_pose,
            modelname="001_bottle",
            model_id=self.bottle1_id,
            convex=True,
        )

        self.add_prohibit_area(self.bottle1, padding=0.05)

        # ==============================================================================
        # 2. Place Bottle 2 (Right Side)
        # ==============================================================================
        self.bottle2_id = np.random.choice(self.id_list)

        # Original Constraints: Right side ([0.05, 0.25]), Positive Y
        bottle2_pose = get_random_safe_pose(
            self,
            xlim=[0.05, 0.25],
            ylim=[0.03, 0.23],
            qpos=[0.65, 0.65, 0.27, 0.27], # Mirrored orientation
            rotate_rand=True,
            rotate_lim=[0, 1, 0],
            padding=0.06
        )

        self.bottle2 = create_actor(
            self,
            pose=bottle2_pose,
            modelname="001_bottle",
            model_id=self.bottle2_id,
            convex=True,
        )

        self.add_prohibit_area(self.bottle2, padding=0.05)

        # ==============================================================================
        # 3. Define Target Areas & Poses
        # ==============================================================================
        # Reserve the target area (front-center) so nothing else spawns there
        target_posi = [-0.2, -0.2, 0.2, -0.02]
        self.prohibited_area.append(target_posi)
        
        self.left_target_pose = [-0.06, -0.105, 1, 0, 1, 0, 0]
        self.right_target_pose = [0.06, -0.105, 1, 0, 1, 0, 0]


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开，取决于你的 robot 定义
        self.together_open_gripper(save_freq=None)

        # Determine which arm to use for each bottle based on their x-coordinate position
        bottle1_arm_tag = ArmTag("left")
        bottle2_arm_tag = ArmTag("right")

        # Grasp both bottles simultaneously with their respective arms
        self.move(
            self.grasp_actor(self.bottle1, arm_tag=bottle1_arm_tag, pre_grasp_dis=0.08),
            self.grasp_actor(self.bottle2, arm_tag=bottle2_arm_tag, pre_grasp_dis=0.08),
        )

        # Lift both bottles up simultaneously
        self.move(
            self.move_by_displacement(arm_tag=bottle1_arm_tag, z=0.1),
            self.move_by_displacement(arm_tag=bottle2_arm_tag, z=0.1),
        )

        # Place both bottles to their target positions simultaneously
        self.move(
            self.place_actor(
                self.bottle1,
                target_pose=self.left_target_pose,
                arm_tag=bottle1_arm_tag,
                functional_point_id=0,
                pre_dis=0.0,
                dis=0.0,
                is_open=False,
            ),
            self.place_actor(
                self.bottle2,
                target_pose=self.right_target_pose,
                arm_tag=bottle2_arm_tag,
                functional_point_id=0,
                pre_dis=0.0,
                dis=0.0,
                is_open=False,
            ),
        )

        self.info["info"] = {
            "{A}": f"001_bottle/base{self.bottle1_id}",
            "{B}": f"001_bottle/base{self.bottle2_id}",
        }
        return self.info

    def check_success(self):
        bottle1_target = self.left_target_pose[:2]
        bottle2_target = self.right_target_pose[:2]
        eps = 0.1
        bottle1_pose = self.bottle1.get_functional_point(0)
        bottle2_pose = self.bottle2.get_functional_point(0)
        if bottle1_pose[2] < 0.78 or bottle2_pose[2] < 0.78:
            self.actor_pose = False
        return (abs(bottle1_pose[0] - bottle1_target[0]) < eps and abs(bottle1_pose[1] - bottle1_target[1]) < eps
                and bottle1_pose[2] > 0.89 and abs(bottle2_pose[0] - bottle2_target[0]) < eps
                and abs(bottle2_pose[1] - bottle2_target[1]) < eps and bottle2_pose[2] > 0.89)
