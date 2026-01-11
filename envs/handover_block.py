from ._base_task import Base_Task
from .utils import *
import sapien
import math, sys, os
from ._GLOBAL_CONFIGS import *

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class handover_block(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)


    def load_actors(self):
        # ==============================================================================
        # 1. Place Long Red Box (The Object to Move)
        # ==============================================================================
        # Original constraints: Left side ([-0.25, -0.05]), Positive Y ([0, 0.25])
        # This places it slightly "behind" the center line, away from the user.
        
        box_pose = get_random_safe_pose(
            self,
            xlim=[-0.25, -0.05],    # Left side
            ylim=[0.0, 0.25],       # Further back on the table
            zlim=[0.842],           # Height for the long box
            qpos=[0.981, 0, 0, 0.195], # Specific tilt/orientation
            rotate_rand=True,
            rotate_lim=[0, 0, 0.2],
            padding=0.1             # Box is tall/long, needs padding
        )

        self.box = create_box(
            self,
            pose=box_pose,
            half_size=(0.03, 0.03, 0.1),
            color=(1, 0, 0),
            name="box",
            boxtype="long",
        )

        # Register Box as Obstacle
        self.add_prohibit_area(self.box, padding=0.1)

        # ==============================================================================
        # 2. Place Blue Target Pad
        # ==============================================================================
        # Original constraints: Right side ([0.1, 0.25]), Positive Y ([0.15, 0.2])
        
        target_pose = get_random_safe_pose(
            self,
            xlim=[0.1, 0.25],       # Right side
            ylim=[0.15, 0.2],       # Back right corner area
            qpos=[1, 0, 0, 0],      # Flat orientation (default)
            rotate_rand=False,      # Keep it aligned
            padding=0.08            # Target is 10x10cm (half_size 0.05), so 8cm padding is good
        )

        self.target = create_box(
            self,
            pose=target_pose,
            half_size=(0.05, 0.05, 0.005),
            color=(0, 0, 1),
            name="target",
            is_static=True,
        )

        self.add_prohibit_area(self.target, padding=0.05)
        
        self.block_middle_pose = [0, 0.0, 0.9, 0, 1, 0, 0]


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开，取决于你的 robot 定义
        self.together_open_gripper(save_freq=None)

        # Determine which arm to use for grasping based on box position
        grasp_arm_tag = ArmTag("left" if self.box.get_pose().p[0] < 0 else "right")
        # The other arm will be used for placing
        place_arm_tag = grasp_arm_tag.opposite

        # Grasp the box with the selected arm
        self.move(
            self.grasp_actor(
                self.box,
                arm_tag=grasp_arm_tag,
                pre_grasp_dis=0.07,
                grasp_dis=0.0,
                contact_point_id=[0, 1, 2, 3],
            ))
        # Lift the box up
        self.move(self.move_by_displacement(grasp_arm_tag, z=0.1))
        # Place the box at initial position [0, 0., 0.9, 0, 1, 0, 0]
        self.move(
            self.place_actor(
                self.box,
                target_pose=self.block_middle_pose,
                arm_tag=grasp_arm_tag,
                functional_point_id=0,
                pre_dis=0,
                dis=0,
                is_open=False,
                constrain="free",
            ))

        # Grasp the box again with the other arm (for repositioning)
        self.move(
            self.grasp_actor(
                self.box,
                arm_tag=place_arm_tag,
                pre_grasp_dis=0.07,
                grasp_dis=0.0,
                contact_point_id=[4, 5, 6, 7],
            ))
        # Open the original grasping arm's gripper
        self.move(self.open_gripper(grasp_arm_tag))
        # Move the original arm up to release the box
        self.move(self.move_by_displacement(grasp_arm_tag, z=0.1, move_axis="arm"))
        # Perform two actions simultaneously:
        # 1. Return the original arm to its origin position
        # 2. Place the box at the target's functional point with precise alignment
        self.move(
            self.back_to_origin(grasp_arm_tag),
            self.place_actor(
                self.box,
                target_pose=self.target.get_functional_point(1, "pose"),
                arm_tag=place_arm_tag,
                functional_point_id=0,
                pre_dis=0.05,
                dis=0.,
                constrain="align",
                pre_dis_axis="fp",
            ),
        )

        return self.info

    def check_success(self):
        box_pos = self.box.get_functional_point(0, "pose").p
        target_pose = self.target.get_functional_point(1, "pose").p
        eps = [0.03, 0.03]
        return (np.all(np.abs(box_pos[:2] - target_pose[:2]) < eps) and abs(box_pos[2] - target_pose[2]) < 0.01
                and self.is_right_gripper_open())
