
from envs._base_task import Base_Task
from envs.utils import *
import sapien
import numpy as np # 确保导入 numpy
import glob

# 这是一个完全生成的类
class gpt_place_bottle_plate(Base_Task):

    # --- 从 LLM Call 1 生成的代码 ---
    
    def load_actors(self):
        PLACEHOLDER = None

        # 1. Target Object (the one to be picked)
        object_modelname='114_bottle'
        object_mass=0.5
        object_is_static=False
        object_prohibit_padding=0.05

        # 2. Container/Target (the one to place on)
        container_modelname='003_plate'
        container_mass=0.3
        container_is_static=True
        container_prohibit_padding=0.08

        # 3. Placement Zones (Simple, non-overlapping)
        # Zone for the target object
        object_xlim=[-0.25, -0.05]
        object_ylim=[-0.1, 0.2]

        # Zone for the container
        container_xlim=[0.05, 0.25]
        container_ylim=[-0.2, 0.2]
        
        # 4. Object & Container Variable Names (IMPORTANT)
        object_var_name='bottle'
        container_var_name='plate'
        
        # --- Don't change any code below this line ---

        # Helper function to find available model IDs from the file system
        def get_available_model_ids(modelname):
            # Note: Assumes 'os' and 'glob' are imported at the top of the file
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

        # 1. Load Target Object
        # Get model IDs dynamically
        available_object_ids = get_available_model_ids(object_modelname)
        if not available_object_ids:
            raise ValueError(f"No available model_data.json files found for {object_modelname}")
        self.selected_object_id = np.random.choice(available_object_ids)
        
        object_pose = rand_pose(
            xlim=object_xlim,
            ylim=object_ylim,
            qpos=[0.707, 0.707, 0.0, 0.0],  # Default horizontal pose
            rotate_rand=True,
            rotate_lim=[0, np.pi / 3, 0],  # Allow random z-axis rotation
        )
        obj_actor = create_actor(
            scene=self,
            pose=object_pose,
            modelname=object_modelname,
            convex=True,
            model_id=self.selected_object_id,
            is_static=object_is_static,
        )
        obj_actor.set_mass(object_mass)
        self.add_prohibit_area(obj_actor, padding=object_prohibit_padding)

        # 2. Load Container Object
        # Get model IDs dynamically
        available_container_ids = get_available_model_ids(container_modelname)
        if not available_container_ids:
            raise ValueError(f"No available model_data.json files found for {container_modelname}")
        self.selected_container_id = np.random.choice(available_container_ids)

        container_pose = rand_pose(
            xlim=container_xlim,
            ylim=container_ylim,
            qpos=[0.707, 0.707, 0.0, 0.0],  # Default horizontal pose
            rotate_rand=True,
            rotate_lim=[0, np.pi / 6, 0],
        )

        # Ensure objects are not too close (simple distance check)
        min_dist_threshold = 0.15
        while np.sqrt(np.sum((object_pose.p[:2] - container_pose.p[:2])**2)) < min_dist_threshold:
            container_pose = rand_pose(
                xlim=container_xlim,
                ylim=container_ylim,
                qpos=[0.707, 0.707, 0.0, 0.0],
                rotate_rand=True,
                rotate_lim=[0, np.pi / 6, 0],
            )

        container_actor = create_actor(
            scene=self,
            pose=container_pose,
            modelname=container_modelname,
            convex=True,
            model_id=self.selected_container_id,
            is_static=container_is_static,
        )
        container_actor.set_mass(container_mass)
        self.add_prohibit_area(container_actor, padding=container_prohibit_padding)

        setattr(self, object_var_name, obj_actor)
        setattr(self, container_var_name, container_actor)

        # 4. Store info for instruction generation
        # self.info["info"] = {
        #     "{A}": f"{object_modelname}/base{self.selected_object_id}",
        #     "{B}": f"{container_modelname}/base{self.selected_container_id}",
        # }
        
    def check_success(self):
        object_var_name='bottle'
        container_var_name='plate'

        object_p = getattr(self, object_var_name, None).get_pose().p
        container_p = getattr(self, container_var_name, None).get_pose().p
        
        eps1 = 0.03
        return (np.all(abs(object_p[:2] - container_p[:2]) < np.array([eps1, eps1]))
                and self.robot.is_left_gripper_open() and self.robot.is_right_gripper_open())
                
    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)



    # --- 从 LLM Call 2 生成的代码 ---
    
    def play_once(self):
        PLACEHOLDER= None
        #object to pick and place, you need change PLACEHOLDER to the actual object variable in the task
        tgt_object=self.bottle
        pre_grasp_dis=0.1
        grasp_dis=0
        contract_point_id_grasp=[0, 1, 2, 3, 4, 5, 6, 7]
        move_by_displacement_z=0.07  # at least 0.1
        target=self.plate
        target_func_point_id=0
        functional_point_id=0
        place_pre_dis=0.1
        place_dis=0.02

        # don't change any code below this line,only need to change PLACEHOLDER above
                        
        object_pose = tgt_object.get_pose().p
        target_pose = target.get_functional_point(target_func_point_id)
        # Select arm based on object's x position (right if positive, left if negative)
        self.arm_tag = ArmTag("right" if object_pose[0] > 0 else "left")

        target_pose[3:] = tgt_object.get_pose().q
        # Grasp the object using selected arm with specific contact point
        self.move(
            self.grasp_actor(
                tgt_object,
                arm_tag=self.arm_tag,
                contact_point_id=contract_point_id_grasp,
                pre_grasp_dis=pre_grasp_dis,
                grasp_dis=grasp_dis,
            ))
        # Lift the object up along z-axis
        self.move(self.move_by_displacement(self.arm_tag, z=move_by_displacement_z, move_axis="arm"))

        # Place the object onto the functional point
        self.move(
            self.place_actor(
                tgt_object,
                target_pose=target_pose,
                arm_tag=self.arm_tag,
                pre_dis=place_pre_dis,
                dis=place_dis,
                functional_point_id=functional_point_id,
            ))
        # Move the arm up by 0.1m after placing
        self.move(self.move_by_displacement(self.arm_tag, z=0.1, move_axis="arm"))

