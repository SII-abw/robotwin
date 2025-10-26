
from envs._base_task import Base_Task
from envs.place_object_stand import place_object_stand
from envs.utils import *
import sapien

class gpt_place_object_stand(place_object_stand):
        def play_once(self):
            # Determine which arm to use based on object's x position
            arm_tag = ArmTag("right" if self.object.get_pose().p[0] > 0 else "left")
    
            # Grasp the object with specified arm
            self.move(self.grasp_actor(self.object, arm_tag=arm_tag, pre_grasp_dis=0.1))
            # Lift the object up by 0.06 meters in z-direction
            self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.06))
    
            # Get the target pose from display stand's functional point
            displaystand_pose = self.displaystand.get_functional_point(0)
    
            # Place the object onto the display stand with free constraint
            self.move(
                self.place_actor(
                    self.object,
                    arm_tag=arm_tag,
                    target_pose=displaystand_pose,
                    constrain="free",
                    pre_dis=0.07,
                ))
    
            # Store information about the objects and arm used in the info dictionary
            self.info["info"] = {
                "{A}": f"{self.selected_modelname}/base{self.selected_model_id}",
                "{B}": f"074_displaystand/base{self.displaystand_id}",
                "{a}": str(arm_tag),
            }
            return self.info
