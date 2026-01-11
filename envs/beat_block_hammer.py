import sys, os
from ._base_task import Base_Task
from .utils import *
import sapien
from ._GLOBAL_CONFIGS import *

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose



class beat_block_hammer(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)


    def load_actors(self):
        # ==============================================================================
        # 1. Place Hammer (Context-Aware)
        # ==============================================================================
        # Original code used a hardcoded pose: [0, -0.06, 0.783]
        # We need to find a safe spot near that area, but checking for collisions first.
        
        # We try to place it centrally, but slightly shifted to avoid direct conflict
        hammer_pose = get_random_safe_pose(
            self,
            xlim=[-0.1, 0.1],      # Center strip
            ylim=[-0.15, -0.05],   # Close to user
            zlim=[0.783],
            qpos=[0, 0, 0.995, 0.105], # Original rotation
            rotate_rand=False,     # Keep specific orientation
            padding=0.15           # Hammer is long, needs generous padding
        )

        self.hammer = create_actor(
            self,
            pose=hammer_pose,
            modelname="020_hammer",
            convex=True,
            model_id=0,
        )
        self.hammer.set_mass(0.001)

        # Register Hammer as an obstacle
        self.add_prohibit_area(self.hammer, padding=0.05)

        # ==============================================================================
        # 2. Place Target Block (Context-Aware)
        # ==============================================================================
        # Original Constraint: abs(x) > 0.05 (Don't spawn in dead center)
        # We use explicit side selection instead of a while loop.
        
        if np.random.rand() < 0.5:
            block_xlim = [-0.25, -0.06] # Left side
        else:
            block_xlim = [0.06, 0.25]   # Right side

        # Get Safe Position for Block (Avoids Microwave AND Hammer)
        block_pose = get_random_safe_pose(
            self,
            xlim=block_xlim,
            ylim=[-0.05, 0.15],
            zlim=[0.76], # Slightly above table
            qpos=[1, 0, 0, 0],
            rotate_rand=True,
            rotate_lim=[0, 0, 0.5],
            padding=0.06 # Box is 5cm wide + extra buffer
        )

        self.block = create_box(
            self,
            pose=block_pose,
            half_size=(0.025, 0.025, 0.025),
            color=(1, 0, 0),
            name="box",
            is_static=True,
        )

        # Register Block as an obstacle
        # Using the standard helper method instead of manual appending
        self.add_prohibit_area(self.block, padding=0.05)


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开，取决于你的 robot 定义
        self.together_open_gripper(save_freq=None)

        # Get the position of the block's functional point
        block_pose = self.block.get_functional_point(0, "pose").p
        # Determine which arm to use based on block position (left if block is on left side, else right)
        arm_tag = ArmTag("left" if block_pose[0] < 0 else "right")

        # Grasp the hammer with the selected arm
        self.move(self.grasp_actor(self.hammer, arm_tag=arm_tag, pre_grasp_dis=0.12, grasp_dis=0.01))
        # Move the hammer upwards
        self.move(self.move_by_displacement(arm_tag, z=0.07, move_axis="arm"))

        # Place the hammer on the block's functional point (position 1)
        self.move(
            self.place_actor(
                self.hammer,
                target_pose=self.block.get_functional_point(1, "pose"),
                arm_tag=arm_tag,
                functional_point_id=0,
                pre_dis=0.06,
                dis=0,
                is_open=False,
            ))

        self.info["info"] = {"{A}": "020_hammer/base0", "{a}": str(arm_tag)}
        return self.info

    def check_success(self):
        hammer_target_pose = self.hammer.get_functional_point(0, "pose").p
        block_pose = self.block.get_functional_point(1, "pose").p
        eps = np.array([0.02, 0.02])
        return np.all(abs(hammer_target_pose[:2] - block_pose[:2]) < eps) and self.check_actors_contact(
            self.hammer.get_name(), self.block.get_name())
