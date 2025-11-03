
from envs._base_task import Base_Task
from envs.shake_bottle import shake_bottle
from envs.utils import *
import sapien

class gpt_shake_bottle(shake_bottle):
    def play_once(self):
        bottle = self.bottle
        bottle_pose = bottle.get_pose()
        bottle_position = bottle_pose.p
        arm_tag = ArmTag("left" if bottle_position[0] < 0 else "right")
        
        self.move(self.grasp_actor(actor=bottle, arm_tag=arm_tag, pre_grasp_dis=0.1, grasp_dis=0))
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1, move_axis='world'))
        
        for _ in range(3):
            self.move(self.move_by_displacement(arm_tag=arm_tag, z=0, move_axis='world'))
            self.move(self.move_by_displacement(arm_tag=arm_tag, z=0, move_axis='world'))
