import glob
from ._base_task import Base_Task
from .utils import *
import sapien
import math, sys, os,  glob
from ._GLOBAL_CONFIGS import *
from copy import deepcopy
import numpy as np

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class place_a2b_right(Base_Task):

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

        object_list = [
            "047_mouse", "048_stapler", "050_bell", "057_toycar",
            "073_rubikscube", "075_bread", "077_phone", "081_playingcards",
            "086_woodenblock", "112_tea-box", "113_coffee-box", "107_soap",
        ]

        # ==============================================================================
        # 1. Select Two Distinct Objects (A and B)
        # ==============================================================================
        # Select Object A
        self.selected_modelname_A = np.random.choice(object_list)
        available_ids_A = get_available_model_ids(self.selected_modelname_A)
        
        # Fallback if asset is missing (prevents crash)
        if not available_ids_A:
            print(f"Warning: No assets for {self.selected_modelname_A}, defaulting to 0")
            available_ids_A = [0]
        self.selected_model_id_A = np.random.choice(available_ids_A)

        # Select Object B (ensure different from A)
        self.selected_modelname_B = np.random.choice(object_list)
        while self.selected_modelname_B == self.selected_modelname_A:
            self.selected_modelname_B = np.random.choice(object_list)
            
        available_ids_B = get_available_model_ids(self.selected_modelname_B)
        if not available_ids_B:
            available_ids_B = [0]
        self.selected_model_id_B = np.random.choice(available_ids_B)

        # ==============================================================================
        # 2. Place Object A (Context-Aware)
        # ==============================================================================
        # We explicitly pick a side (Left or Right) to avoid the center and ensure separation from B
        if np.random.rand() < 0.5:
            xlim_A = [-0.25, -0.1] # Left
        else:
            xlim_A = [0.1, 0.25]   # Right

        # Get Safe Pose for A
        # Checks against Microwave, Skillet, etc.
        pose_A = get_random_safe_pose(
            self,
            xlim=xlim_A,
            ylim=[-0.2, 0.0],
            qpos=[0.5, 0.5, 0.5, 0.5],
            rotate_rand=True,
            rotate_lim=[0, 3.14, 0],
            padding=0.08 # Average object size
        )

        self.object = create_actor(
            self,
            pose=pose_A,
            modelname=self.selected_modelname_A,
            convex=True,
            model_id=self.selected_model_id_A,
        )
        self.object.set_mass(0.05)
        
        self.add_prohibit_area(self.object, padding=0.05)

        # ==============================================================================
        # 3. Place Object B (Guaranteed Separation)
        # ==============================================================================
        # To satisfy distance > 0.19 robustly, we place B on the OPPOSITE side of A.
        
        if pose_A.p[0] < 0: 
            xlim_B = [0.1, 0.25]    # A is Left -> B is Right
        else:
            xlim_B = [-0.25, -0.1]  # A is Right -> B is Left

        # Get Safe Pose for B
        # get_random_safe_pose will ensures it doesn't hit Microwave, Skillet, or Object A
        pose_B = get_random_safe_pose(
            self,
            xlim=xlim_B,
            ylim=[-0.2, 0.0],
            qpos=[0.5, 0.5, 0.5, 0.5],
            rotate_rand=True,
            rotate_lim=[0, 3.14, 0],
            padding=0.08
        )

        self.target_object = create_actor(
            self,
            pose=pose_B,
            modelname=self.selected_modelname_B,
            convex=True,
            model_id=self.selected_model_id_B,
        )
        self.target_object.set_mass(0.05)

        self.add_prohibit_area(self.target_object, padding=0.05)


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开
        self.together_open_gripper(save_freq=None)

        # Determine which arm to use based on object's x position (right if positive, left if negative)
        arm_tag = ArmTag("right" if self.object.get_pose().p[0] > 0 else "left")

        # Grasp the object with specified arm using pre-grasp distance of 0.1
        self.move(self.grasp_actor(self.object, arm_tag=arm_tag, pre_grasp_dis=0.1))
        # Lift the object upward by 0.1 units along z-axis using arm movement
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1, move_axis="arm"))

        # Calculate the target place pose by offsetting target's x position by +0.13
        target_pose = self.target_object.get_pose().p.tolist()
        target_pose[0] += 0.13

        # Place the object at the calculated target pose
        self.move(self.place_actor(self.object, arm_tag=arm_tag, target_pose=target_pose))

        # Store information about the objects and arm used in the info dictionary
        self.info["info"] = {
            "{A}": f"{self.selected_modelname_A}/base{self.selected_model_id_A}",
            "{B}": f"{self.selected_modelname_B}/base{self.selected_model_id_B}",
            "{a}": str(arm_tag),
        }
        return self.info

    def check_success(self):
        object_pose = self.object.get_pose().p
        target_pos = self.target_object.get_pose().p
        distance = np.sqrt(np.sum((object_pose[:2] - target_pos[:2])**2))
        return np.all(distance < 0.2 and distance > 0.08 and object_pose[0] > target_pos[0]
                      and abs(object_pose[1] - target_pos[1]) < 0.05 and self.robot.is_left_gripper_open()
                      and self.robot.is_right_gripper_open())
