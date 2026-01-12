from copy import deepcopy
from ._base_task import Base_Task
from .utils import *
import sapien
import math
import glob, sys, os
import numpy as np

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class place_object_scale(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)

    def load_actors(self):
        # ==============================================================================
        # Helper: Get Available Model IDs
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
        # 1. Place Source Object (Mouse, Stapler, or Bell)
        # ==============================================================================
        object_list = ["047_mouse", "048_stapler", "050_bell"]
        self.selected_modelname = np.random.choice(object_list)
        
        # Robust ID loading
        available_model_ids = get_available_model_ids(self.selected_modelname)
        if not available_model_ids:
            # Fallback to prevent crash if assets are missing
            print(f"Warning: No assets for {self.selected_modelname}, using ID 0")
            available_model_ids = [0]
        self.selected_model_id = np.random.choice(available_model_ids)

        # Constraint: Avoid center (abs(x) < 0.02)
        # We explicitly pick a side (Left or Right)
        if np.random.rand() < 0.5:
            obj_xlim = [-0.25, -0.05] # Left
        else:
            obj_xlim = [0.05, 0.25]   # Right

        # Get Safe Pose
        # Checks against Microwave, Skillet, etc.
        obj_pose = get_random_safe_pose(
            self,
            xlim=obj_xlim,
            ylim=[-0.2, 0.05],
            qpos=[0.5, 0.5, 0.5, 0.5], 
            rotate_rand=True,
            rotate_lim=[0, 3.14, 0],
            padding=0.06
        )

        self.object = create_actor(
            self,
            pose=obj_pose,
            modelname=self.selected_modelname,
            convex=True,
            model_id=self.selected_model_id,
        )
        self.object.set_mass(0.05)
        
        # Register Object immediately
        # We use standard padding here
        self.add_prohibit_area(self.object, padding=0.05)

        # ==============================================================================
        # 2. Place Electronic Scale (Same Side, Safe Distance)
        # ==============================================================================
        self.scale_id = np.random.choice([0, 1, 5, 6])
        
        # We stay on the same side as the object (as per original logic)
        scale_xlim = obj_xlim 

        # Distance Logic:
        # Original req: distance > 0.15
        # Current Object Padding: 0.05 (already registered)
        # If we request Scale Padding: 0.12
        # Then get_random_safe_pose ensures the exclusion zones do not overlap.
        # Center-to-Center Distance ~= 0.05 + 0.12 = 0.17m (Safe!)
        
        scale_pose = get_random_safe_pose(
            self,
            xlim=scale_xlim,
            ylim=[-0.2, 0.05],
            qpos=[0.5, 0.5, 0.5, 0.5],
            rotate_rand=True,
            rotate_lim=[0, 3.14, 0],
            padding=0.12 # Larger padding forces it away from the object
        )

        self.scale = create_actor(
            self,
            pose=scale_pose,
            modelname="072_electronicscale",
            model_id=self.scale_id,
            convex=True,
        )
        self.scale.set_mass(0.05)

        self.add_prohibit_area(self.scale, padding=0.05)

        
    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开
        self.together_open_gripper(save_freq=None)

        # Determine which arm to use based on object's x position (right if positive, left if negative)
        self.arm_tag = ArmTag("right" if self.object.get_pose().p[0] > 0 else "left")

        # Grasp the object with the selected arm
        self.move(self.grasp_actor(self.object, arm_tag=self.arm_tag))

        # Lift the object up by 0.15 meters in z-axis
        self.move(self.move_by_displacement(arm_tag=self.arm_tag, z=0.15))

        # Place the object on the scale's functional point with free constraint,
        # using pre-placement distance of 0.05m and final placement distance of 0.005m
        self.move(
            self.place_actor(
                self.object,
                arm_tag=self.arm_tag,
                target_pose=self.scale.get_functional_point(0),
                constrain="free",
                pre_dis=0.05,
                dis=0.005,
            ))

        # Record information about the objects and arm used for the task
        self.info["info"] = {
            "{A}": f"072_electronicscale/base{self.scale_id}",
            "{B}": f"{self.selected_modelname}/base{self.selected_model_id}",
            "{a}": str(self.arm_tag),
        }
        return self.info

    def check_success(self):
        object_pose = self.object.get_pose().p
        scale_pose = self.scale.get_functional_point(0)
        distance_threshold = 0.035
        distance = np.linalg.norm(np.array(scale_pose[:2]) - np.array(object_pose[:2]))
        check_arm = (self.is_left_gripper_open if self.arm_tag == "left" else self.is_right_gripper_open)
        return (distance < distance_threshold and object_pose[2] > (scale_pose[2] - 0.01) and check_arm())
