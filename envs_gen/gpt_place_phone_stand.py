
from envs._base_task import Base_Task
from envs.place_phone_stand import place_phone_stand
from envs.utils import *
import sapien

class gpt_place_phone_stand(place_phone_stand):
    def play_once(self):
        phone_pose = self.phone.get_pose()
        phone_position = phone_pose.p
        arm_tag = ArmTag("left" if phone_position[0] < 0 else "right")
        self.move(self.grasp_actor(actor=self.phone, arm_tag=arm_tag, pre_grasp_dis=0.1, grasp_dis=0))
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.07, move_axis='world'))
        target_pose = self.stand.get_functional_point(0, "pose")
        self.move(self.place_actor(actor=self.phone, arm_tag=arm_tag, target_pose=target_pose, functional_point_id=0, pre_dis=0.1, dis=0.02, is_open=True, constrain='align', pre_dis_axis='fp'))
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.07, move_axis='world'))
        self.move(self.back_to_origin(arm_tag=arm_tag))
