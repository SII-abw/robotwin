
from envs._base_task import Base_Task
from envs.clear_desktop import clear_desktop
from envs.utils import *
import sapien
import numpy as np

class gpt_clear_desktop(clear_desktop):
    def play_once(self):
        left_arm = ArmTag("left")
        right_arm = ArmTag("right")

        # Process the first bottle (left)
        self.move(self.grasp_actor(self.bottle1, arm_tag=left_arm))
        self.move(self.move_by_displacement(arm_tag=left_arm, z=0.15))
        
        drop_pose_1 = self.trash_bin.get_functional_point(0, "pose")
        drop_pose_1.q=self.bottle1.get_pose().q
        self.move(self.place_actor(
            actor=self.bottle1,
            arm_tag=left_arm,
            target_pose=drop_pose_1,
            is_open=False,
            constrain="align"
        ))
        
        self.move(self.open_gripper(arm_tag=left_arm))
        self.move(self.back_to_origin(arm_tag=left_arm))

        # Process the second bottle (right)
        self.move(self.grasp_actor(self.bottle2, arm_tag=right_arm))
        self.move(self.move_by_displacement(arm_tag=right_arm, z=0.15))
        
        drop_pose_2 = self.trash_bin.get_functional_point(0, "pose")
        drop_pose_2.q=self.bottle2.get_pose().q
        self.move(self.place_actor(
            actor=self.bottle2,
            arm_tag=right_arm,
            target_pose=drop_pose_2,
            is_open=False,
            constrain="align"
        ))
        
        self.move(self.open_gripper(arm_tag=right_arm))
        self.move(self.back_to_origin(arm_tag=right_arm))
