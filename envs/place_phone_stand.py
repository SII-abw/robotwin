import sys, os
from ._base_task import Base_Task
from .utils import *
import sapien
from copy import deepcopy

# --- 1. 路径修复 (确保能导入 utils 和 code_gen) ---
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class place_phone_stand(Base_Task):

    def setup_demo(self, is_test=False, **kwargs):
        super()._init_task_env_(**kwargs)

    
    def load_actors(self):
        """
        Loads phone and stand using Context-Aware Instantiation.
        """
        tag = np.random.randint(2)
        ori_quat = [
            [0.707, 0.707, 0, 0],
            [0.5, 0.5, 0.5, 0.5],
            [0.5, 0.5, -0.5, -0.5],
            [0.5, 0.5, -0.5, -0.5],
            [0.5, -0.5, 0.5, -0.5],
        ]
        
        # Partition logic (Left vs Right side of table)
        if tag == 0:
            phone_x_lim = [-0.25, -0.05]
            stand_x_lim = [-0.15, 0.0]
        else:
            phone_x_lim = [0.05, 0.25]
            stand_x_lim = [0, 0.15]

        # -------------------------------------------------------------
        # 1. Load Phone (Context-Aware)
        # -------------------------------------------------------------
        self.phone_id = np.random.choice([0, 1, 2, 4], 1)[0]
        
        # [Algo B] Use get_random_safe_pose instead of raw rand_pose
        # This checks against Task 1's objects
        phone_pose = get_random_safe_pose(
            self, 
            xlim=phone_x_lim, 
            ylim=[-0.2, 0.0], 
            zlim=[0.75],                 # Ensure correct height
            qpos=ori_quat[self.phone_id], # Pass original orientation
            rotate_rand=True,            # Enable random rotation
            rotate_lim=[0, 0.7, 0],      # Y-axis rotation limit
            padding=0.05                 # Buffer distance from other objects
        )

        # Assuming create_actor is available in your class or via env
        # Note: In ChainExecutor, we usually attach objects to 'env'
        self.phone = create_actor(
            scene=self, 
            pose=phone_pose,
            modelname="077_phone",
            convex=True,
            model_id=self.phone_id,
        )
        self.phone.set_mass(0.01)

        # [CRITICAL STEP] Register Phone as a Prohibited Area
        # This ensures the Stand (and future Task 3 objects) won't spawn inside the phone.
        self.add_prohibit_area(self.phone, padding=0.05)


        # -------------------------------------------------------------
        # 2. Load Stand (Context-Aware)
        # -------------------------------------------------------------
        # The manual `while` loop is no longer needed because get_random_safe_pose
        # will automatically check against `self.phone` which we just added.
        
        stand_pose = get_random_safe_pose(
            self,
            xlim=stand_x_lim,
            ylim=[0, 0.2],
            zlim=[0.75],
            qpos=[0.707, 0.707, 0, 0],
            rotate_rand=False, # Stand is static/fixed orientation
            padding=0.05
        )

        self.stand_id = np.random.choice([1, 2], 1)[0]
        self.stand = create_actor(
            scene=self,
            pose=stand_pose,
            modelname="078_phonestand",
            convex=True,
            model_id=self.stand_id,
            is_static=True,
        )
        
        # Register Stand as Prohibited Area for subsequent tasks
        self.add_prohibit_area(self.stand, padding=0.05)
        
        print(f"   -> [Context-Aware] Placed Phone at {phone_pose.p}, Stand at {stand_pose.p}")


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开，取决于你的 robot 定义
        # print(f"\nLeft Right Gripper Init Val: {self.robot.get_left_gripper_val()}, {self.robot.get_right_gripper_val()}")
        self.together_open_gripper(save_freq=None)
        # print(f"Left Right Gripper Init Val: {self.robot.get_left_gripper_val()}, {self.robot.get_right_gripper_val()}\n")

        # Determine which arm to use based on phone's position (left if phone is on left side, else right)
        arm_tag = ArmTag("left" if self.phone.get_pose().p[0] < 0 else "right")

        # Grasp the phone with specified arm
        self.move(self.grasp_actor(self.phone, arm_tag=arm_tag, pre_grasp_dis=0.08))

        # Get stand's functional point as target for placement
        stand_func_pose = self.stand.get_functional_point(0)

        # Place the phone onto the stand's functional point with alignment constraint
        self.move(
            self.place_actor(
                self.phone,
                arm_tag=arm_tag,
                target_pose=stand_func_pose,
                functional_point_id=0,
                dis=0,
                constrain="align",
            ))

        self.info["info"] = {
            "{A}": f"077_phone/base{self.phone_id}",
            "{B}": f"078_phonestand/base{self.stand_id}",
            "{a}": str(arm_tag),
        }
        return self.info

    def check_success(self):
        phone_func_pose = np.array(self.phone.get_functional_point(0))
        stand_func_pose = np.array(self.stand.get_functional_point(0))
        eps = np.array([0.045, 0.04, 0.04])
        return (np.all(np.abs(phone_func_pose - stand_func_pose)[:3] < eps) and self.is_left_gripper_open()
                and self.is_right_gripper_open())
