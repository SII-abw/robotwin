
from envs._base_task import Base_Task
from envs.place_object_basket import place_object_basket
from envs.utils import *
import sapien

class gpt_place_object_basket(place_object_basket):
    def play_once(self):
        object_pose = self.object.get_pose()
        object_position = object_pose.p
        first_arm_tag = ArmTag("left" if object_position[0] < 0 else "right")
        second_arm_tag = ArmTag("right" if first_arm_tag.arm == "left" else "left")
        
        self.move(self.grasp_actor(actor=self.object, arm_tag=first_arm_tag))
        self.move(self.move_by_displacement(arm_tag=first_arm_tag, z=0.07, move_axis='world'))
        
        basket_target_pose = self.basket.get_functional_point(0, "pose")
        self.move(self.place_actor(actor=self.object, arm_tag=first_arm_tag, target_pose=basket_target_pose, functional_point_id=0, pre_dis=0.1, dis=0.02, is_open=True, constrain='free', pre_dis_axis='fp'))
        self.move(self.move_by_displacement(arm_tag=first_arm_tag, z=0.07, move_axis='world'))
        
        self.move(self.grasp_actor(actor=self.basket, arm_tag=second_arm_tag, contact_point_id=[0,1]))
        self.move(self.move_by_displacement(arm_tag=second_arm_tag, z=0.05, move_axis='world'))
