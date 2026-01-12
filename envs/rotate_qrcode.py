from ._base_task import Base_Task
from .utils import *
import sapien, sys, os
from copy import deepcopy

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class rotate_qrcode(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)

    def load_actors(self):
        # ==============================================================================
        # 1. Place Payment QR Code (Context-Aware)
        # ==============================================================================
        self.model_id = np.random.choice([0, 1, 2, 3])

        # Constraint: Avoid center (abs(x) < 0.05).
        # We explicitly pick Left (<-0.05) or Right (>0.05) to guarantee this.
        if np.random.rand() < 0.5:
            qr_xlim = [-0.25, -0.06] # Left
        else:
            qr_xlim = [0.06, 0.25]   # Right

        # Get Safe Pose
        # Checks against Microwave, Skillet, Cabinet, etc.
        qrcode_pose = get_random_safe_pose(
            self,
            xlim=qr_xlim,
            ylim=[-0.2, 0.0],
            qpos=[0, 0, 0.707, 0.707], # Vertical orientation usually
            rotate_rand=True,
            rotate_lim=[0, 0.7, 0],    # Slight rotation allowed
            padding=0.08               # Sign width + buffer
        )

        self.qrcode = create_actor(
            self,
            pose=qrcode_pose,
            modelname="070_paymentsign",
            convex=True,
            model_id=self.model_id,
        )

        # Register QR Code immediately
        # Using generous padding (0.12) as per original code to keep area clear
        self.add_prohibit_area(self.qrcode, padding=0.07)

        # ==============================================================================
        # 2. Define Target Pose (Phone Goal)
        # ==============================================================================
        # If QR code is on Left, target is further Left (-0.2).
        # If QR code is on Right, target is further Right (0.2).
        # Note: We rely on the fact that qr_xlim ensures p[0] is distinctly < 0 or > 0.
        target_x = -0.2 if qrcode_pose.p[0] < 0 else 0.2
        
        # Ensure z-height includes table bias if present (default 0 if not set)
        z_bias = getattr(self, 'table_z_bias', 0)
        
        # Target pose for the end-effector/phone to reach
        self.target_pose = [target_x, -0.15, 0.74 + z_bias, 1, 0, 0, 0]

    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开
        self.together_open_gripper(save_freq=None)

        # Determine which arm to use based on QR code position (left if on left side, right otherwise)
        arm_tag = ArmTag("left" if self.qrcode.get_pose().p[0] < 0 else "right")

        # Grasp the QR code with specified pre-grasp distance
        self.move(self.grasp_actor(self.qrcode, arm_tag=arm_tag, pre_grasp_dis=0.05))

        # Lift the QR code vertically by 0.07 meters
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.07))

        # Place the QR code at the target position with specified placement parameters
        self.move(
            self.place_actor(
                self.qrcode,
                arm_tag=arm_tag,
                target_pose=self.target_pose,
                pre_dis=0.07,
                dis=0.01,
                constrain="align",
            ))

        self.info["info"] = {
            "{A}": f"070_paymentsign/base{self.model_id}",
            "{a}": str(arm_tag),
        }
        return self.info

    def check_success(self):
        qrcode_quat = self.qrcode.get_pose().q
        qrcode_pos = self.qrcode.get_pose().p
        target_quat = [0.707, 0.707, 0, 0]
        if qrcode_quat[0] < 0:
            qrcode_quat = qrcode_quat * -1
        eps = 0.05
        return (np.all(np.abs(qrcode_quat - target_quat) < eps) and qrcode_pos[2] < 0.75 + self.table_z_bias
                and self.is_left_gripper_open() and self.is_right_gripper_open())
