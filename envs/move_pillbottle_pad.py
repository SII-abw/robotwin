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


class move_pillbottle_pad(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)


    def load_actors(self):
        # ==============================================================================
        # 1. Place Pill Bottle
        # ==============================================================================
        self.pillbottle_id = np.random.choice([1, 2, 3, 4, 5])

        # Constraint: Avoid center (abs(x) < 0.05)
        # We explicitly pick a side (Left or Right)
        if np.random.rand() < 0.5:
            bottle_xlim = [-0.25, -0.05] # Left
        else:
            bottle_xlim = [0.05, 0.25]   # Right

        bottle_pose = get_random_safe_pose(
            self,
            xlim=bottle_xlim,
            ylim=[-0.1, 0.1],
            qpos=[0.5, 0.5, 0.5, 0.5], # Original orientation
            rotate_rand=False,
            padding=0.06 # Bottle width ~0.04-0.05
        )

        self.pillbottle = create_actor(
            self,
            pose=bottle_pose,
            modelname="080_pillbottle",
            model_id=self.pillbottle_id,
            convex=True,
        )
        self.pillbottle.set_mass(0.05)
        
        self.add_prohibit_area(self.pillbottle, padding=0.05)

        # ==============================================================================
        # 2. Place Target Pad (Same Side, Distance > 0.1m)
        # ==============================================================================
        # The original code forces the target to be on the SAME side as the bottle.
        # It also enforces a distance of > 0.1m.
        
        # We use the same xlim as the bottle (bottle_xlim)
        # We assume get_random_safe_pose handles the "prohibited area" of the bottle we just added.
        # Since we added padding=0.05 for the bottle, and will request padding=0.05 for the target,
        # the centers will be at least 0.1m apart naturally if they don't overlap.
        
        target_pose = get_random_safe_pose(
            self,
            xlim=bottle_xlim,     # Stay on the same side
            ylim=[-0.2, 0.1],     # Slightly wider Y range per original code
            qpos=[1, 0, 0, 0],
            rotate_rand=False,
            padding=0.06          # Target half_size is 0.04 -> 0.06 ensures gap
        )

        self.target = create_box(
            self,
            pose=target_pose,
            half_size=[0.04, 0.04, 0.0005],
            color=(0, 0, 1),
            name="box",
            is_static=True,
        )

        self.add_prohibit_area(self.target, padding=0.05)


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开，取决于你的 robot 定义
        self.together_open_gripper(save_freq=None)

        # Determine which arm to use based on pillbottle's position (right if on right side, left otherwise)
        arm_tag = ArmTag("right" if self.pillbottle.get_pose().p[0] > 0 else "left")

        # Grasp the pillbottle
        self.move(self.grasp_actor(self.pillbottle, arm_tag=arm_tag, pre_grasp_dis=0.06, gripper_pos=0))

        # Lift up the pillbottle by 0.1 meters in z-axis
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.05))

        # Get the target pose for placing the pillbottle
        target_pose = self.target.get_functional_point(1)
        # Place the pillbottle at the target pose
        self.move(
            self.place_actor(self.pillbottle,
                             arm_tag=arm_tag,
                             target_pose=target_pose,
                             pre_dis=0.05,
                             dis=0,
                             functional_point_id=0,
                             pre_dis_axis='fp'))

        self.info["info"] = {
            "{A}": f"080_pillbottle/base{self.pillbottle_id}",
            "{a}": str(arm_tag),
        }

        return self.info

    def check_success(self):
        pillbottle_pos = self.pillbottle.get_pose().p
        target_pos = self.target.get_pose().p
        eps1 = 0.015
        return (np.all(abs(pillbottle_pos[:2] - target_pos[:2]) < np.array([eps1, eps1]))
                and np.abs(self.pillbottle.get_pose().p[2] - (0.741 + self.table_z_bias)) < 0.005
                and self.robot.is_left_gripper_open() and self.robot.is_right_gripper_open())
