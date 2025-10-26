
from envs._base_task import Base_Task
from envs.move_stapler_pad import move_stapler_pad
from envs.utils import *
import sapien

class gpt_move_stapler_pad(move_stapler_pad):
    def play_once(self):
        # Variable definitions
        tgt_object = self.stapler
        pre_grasp_dis = 0.1
        grasp_dis = 0
        move_by_displacement_z = 0.1
        target = self.pad_pose
        place_pre_dis = 0.1
        place_dis = 0.0
        constrain_type = "align"
        
        # Determine which arm to use based on stapler's position (right if on positive x, left otherwise)
        arm_tag = ArmTag("right" if tgt_object.get_pose().p[0] > 0 else "left")

        # Grasp the stapler with specified arm
        self.move(self.grasp_actor(tgt_object, arm_tag=arm_tag, pre_grasp_dis=pre_grasp_dis))
        # Move the arm upward by 0.1 meters along z-axis
        self.move(self.move_by_displacement(arm_tag, z=move_by_displacement_z, move_axis="arm"))

        # Place the stapler at target pose with alignment constraint
        self.move(
            self.place_actor(
                tgt_object,
                target_pose=target,
                arm_tag=arm_tag,
                pre_dis=place_pre_dis,
                dis=place_dis,
                constrain=constrain_type,
            ))

        self.info["info"] = {
            "{A}": f"048_stapler/base{self.stapler_id}",
            "{B}": self.color_name,
            "{a}": str(arm_tag),
        }
        return self.info
