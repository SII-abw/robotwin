
from envs._base_task import Base_Task
from envs.place_object_scale import place_object_scale
from envs.utils import *
import sapien

class gpt_place_object_scale(place_object_scale):
    def play_once(self):
        # Variable definitions
        tgt_object = self.object
        pre_grasp_dis = 0.1
        grasp_dis = 0
        lift_displacement_z = 0.15
        target_actor = self.scale
        target_func_point_id = 0
        place_pre_dis = 0.05
        place_dis = 0.005
        place_constrain = "free"
        
        # Determine which arm to use based on object's x position (right if positive, left if negative)
        self.arm_tag = ArmTag("right" if tgt_object.get_pose().p[0] > 0 else "left")

        # Grasp the object with the selected arm
        self.move(self.grasp_actor(tgt_object, arm_tag=self.arm_tag, pre_grasp_dis=pre_grasp_dis, grasp_dis=grasp_dis))

        # Lift the object up by 0.15 meters in z-axis
        self.move(self.move_by_displacement(arm_tag=self.arm_tag, z=lift_displacement_z))

        # Place the object on the scale's functional point with free constraint,
        # using pre-placement distance of 0.05m and final placement distance of 0.005m
        self.move(
            self.place_actor(
                tgt_object,
                arm_tag=self.arm_tag,
                target_pose=target_actor.get_functional_point(target_func_point_id),
                constrain=place_constrain,
                pre_dis=place_pre_dis,
                dis=place_dis,
            ))

        # Record information about the objects and arm used for the task
        self.info["info"] = {
            "{A}": f"072_electronicscale/base{self.scale_id}",
            "{B}": f"{self.selected_modelname}/base{self.selected_model_id}",
            "{a}": str(self.arm_tag),
        }
        return self.info
