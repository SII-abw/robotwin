from ._base_task import Base_Task
from .utils import *
import sapien
import glob, sys, os

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class put_object_cabinet(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags, table_static=False)

    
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
        # 1. Place Cabinet (Back Center Target)
        # ==============================================================================
        self.model_name = "036_cabinet"
        self.model_id = 46653 # Fixed ID as per original code

        # Cabinet is placed in the back (y=0.155) and center (x~0).
        # We need to ensure this doesn't clip with the Microwave (Task 1) or others.
        cabinet_pose = get_random_safe_pose(
            self,
            xlim=[-0.05, 0.05],
            ylim=[0.15, 0.16],
            qpos=[1, 0, 0, 1],         # Original orientation
            rotate_rand=False,
            rotate_lim=[0, 0, np.pi / 16],
            padding=0.15               # Cabinet is large, needs generous padding
        )

        # Note: Using create_sapien_urdf_obj directly with the safe pose
        self.cabinet = create_sapien_urdf_obj(
            scene=self,
            modelname=self.model_name,
            modelid=self.model_id,
            pose=cabinet_pose,
            fix_root_link=True,
        )

        self.add_prohibit_area(self.cabinet, padding=0.05)
        # Explicitly reserve the area in front of it as requested in original
        self.prohibited_area.append([-0.15, -0.3, 0.15, 0.3])

        # ==============================================================================
        # 2. Place Object to be Stored (Far Side)
        # ==============================================================================
        object_list = [
            "047_mouse", "048_stapler", "057_toycar", "073_rubikscube",
            "075_bread", "077_phone", "081_playingcards",
            "112_tea-box", "113_coffee-box", "107_soap",
        ]
        self.selected_modelname = np.random.choice(object_list)
        
        available_model_ids = get_available_model_ids(self.selected_modelname)
        if not available_model_ids:
            # Fallback
            print(f"Warning: No assets for {self.selected_modelname}, using ID 0")
            available_model_ids = [0]
        self.selected_model_id = np.random.choice(available_model_ids)

        # Constraint: abs(x) > 0.2 (Far Left or Far Right)
        if np.random.rand() < 0.5:
            obj_xlim = [-0.32, -0.2] # Far Left
        else:
            obj_xlim = [0.2, 0.32]   # Far Right

        obj_pose = get_random_safe_pose(
            self,
            xlim=obj_xlim,
            ylim=[-0.2, -0.1],
            qpos=[0.707, 0.707, 0.0, 0.0],
            rotate_rand=True,
            rotate_lim=[0, np.pi / 3, 0],
            padding=0.06
        )

        self.object = create_actor(
            self,
            pose=obj_pose,
            modelname=self.selected_modelname,
            convex=True,
            model_id=self.selected_model_id,
        )
        self.object.set_mass(0.01)

        self.add_prohibit_area(self.object, padding=0.005)


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开
        self.together_open_gripper(save_freq=None)

        arm_tag = ArmTag("right" if self.object.get_pose().p[0] > 0 else "left")
        self.arm_tag = arm_tag
        self.origin_z = self.object.get_pose().p[2]

        # Grasp the object and grasp the drawer bar
        self.move(self.grasp_actor(self.object, arm_tag=arm_tag, pre_grasp_dis=0.1))
        self.move(self.grasp_actor(self.cabinet, arm_tag=arm_tag.opposite, pre_grasp_dis=0.05))

        # Pull the drawer
        for _ in range(4):
            self.move(self.move_by_displacement(arm_tag=arm_tag.opposite, y=-0.04))

        # Lift the object
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.15))

        # Place the object into the cabinet
        target_pose = self.cabinet.get_functional_point(0)
        self.move(self.place_actor(
            self.object,
            arm_tag=arm_tag,
            target_pose=target_pose,
            pre_dis=0.13,
            dis=0.1,
        ))

        self.info["info"] = {
            "{A}": f"{self.selected_modelname}/base{self.selected_model_id}",
            "{B}": f"036_cabinet/base{0}",
            "{a}": str(arm_tag),
            "{b}": str(arm_tag.opposite),
        }
        return self.info

    def check_success(self):
        object_pose = self.object.get_pose().p
        target_pose = self.cabinet.get_functional_point(0)
        tag = np.all(abs(object_pose[:2] - target_pose[:2]) < np.array([0.05, 0.05]))
        return ((object_pose[2] - self.origin_z) > 0.007 and (object_pose[2] - self.origin_z) < 0.12 and tag
                and self.robot.is_left_gripper_open() if self.arm_tag == "left" else self.robot.is_right_gripper_open())
