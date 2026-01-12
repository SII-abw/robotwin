from ._base_task import Base_Task
from .utils import *
import sapien
import math
import glob, sys, os
from copy import deepcopy

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class place_object_stand(Base_Task):

    def setup_demo(self, is_test=False, **kwags):
        super()._init_task_env_(**kwags)


    def load_actors(self):
        # ==============================================================================
        # Get Available Model IDs
        # ==============================================================================
        def get_available_model_ids(modelname):
            asset_path = os.path.join("assets/objects", modelname)
            json_files = glob.glob(os.path.join(asset_path, "model_data*.json"))
            available_ids = []
            for file in json_files:
                base = os.path.basename(file)
                try:
                    idx = int(base.replace("model_data", "").replace(".json", ""))
                    available_ids.append(idx)
                except ValueError:
                    continue
            return available_ids

        # ==============================================================================
        # 1. Place Source Object (Far Side)
        # ==============================================================================
        # Original logic: abs(x) > 0.2. 
        # We explicitly pick Left (<-0.2) or Right (>0.2) to satisfy this safely.
        if np.random.rand() < 0.5:
            obj_xlim = [-0.28, -0.2] # Left
        else:
            obj_xlim = [0.2, 0.28]   # Right

        # Get Safe Pose
        # Checks against Microwave, Skillet, etc.
        obj_pose = get_random_safe_pose(
            self,
            xlim=obj_xlim,
            ylim=[-0.05, 0.05],
            qpos=[0.707, 0.707, 0.0, 0.0],
            rotate_rand=True,
            rotate_lim=[0, np.pi / 3, 0],
            padding=0.06
        )

        object_list = [
            "047_mouse", "048_stapler", "050_bell", "073_rubikscube",
            "057_toycar", "079_remotecontrol",
        ]
        self.selected_modelname = np.random.choice(object_list)
        
        available_model_ids = get_available_model_ids(self.selected_modelname)
        if not available_model_ids:
            # Fallback to prevent crash
            print(f"Warning: No assets for {self.selected_modelname}, using ID 0")
            available_model_ids = [0]
            
        self.selected_model_id = np.random.choice(available_model_ids)
        
        self.object = create_actor(
            self,
            pose=obj_pose,
            modelname=self.selected_modelname,
            convex=True,
            model_id=self.selected_model_id,
        )
        self.object.set_mass(0.01)

        self.add_prohibit_area(self.object, padding=0.05)

        # ==============================================================================
        # 2. Place Display Stand (Near Center)
        # ==============================================================================
        # Logic: If object is Right (>0), Stand is slightly Right of Center ([0.0, 0.05]).
        #        If object is Left (<0), Stand is slightly Left of Center ([-0.05, 0.0]).
        # This keeps the stand accessible but distinct from the object's far spawn point.
        
        if obj_pose.p[0] > 0:
            stand_xlim = [0.0, 0.05]
        else:
            stand_xlim = [-0.05, 0.0]

        # Get Safe Pose for Stand
        # Padding ensures it doesn't overlap with the object (though xlims are far apart anyway)
        stand_pose = get_random_safe_pose(
            self,
            xlim=stand_xlim,
            ylim=[-0.15, -0.1],
            qpos=[0.707, 0.707, 0.0, 0.0],
            rotate_rand=True,
            rotate_lim=[0, np.pi / 6, 0],
            padding=0.08
        )

        self.displaystand_id = np.random.choice([0, 1, 2, 3, 4])
        self.displaystand = create_actor(
            self,
            pose=stand_pose,
            modelname="074_displaystand",
            convex=True,
            model_id=self.displaystand_id,
        )
        self.displaystand.set_mass(0.01)

        self.add_prohibit_area(self.displaystand, padding=0.05)



    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开
        self.together_open_gripper(save_freq=None)

        print(f'old class place_object_stand')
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

    def check_success(self):
        object_pose = self.object.get_pose().p
        displaystand_pose = self.displaystand.get_pose().p
        eps1 = 0.03
        return (np.all(abs(object_pose[:2] - displaystand_pose[:2]) < np.array([eps1, eps1]))
                and self.robot.is_left_gripper_open() and self.robot.is_right_gripper_open())
