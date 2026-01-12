from ._base_task import Base_Task
from .utils import *
import sapien
import math, sys, os

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class shake_bottle(Base_Task):

    def setup_demo(self, is_test=False, **kwags):
        super()._init_task_env_(**kwags)

    
    def load_actors(self):
        # ==============================================================================
        # 1. Place Bottle (Side Placement)
        # ==============================================================================
        self.id_list = [i for i in range(20)]
        self.bottle_id = np.random.choice(self.id_list)

        # Constraint: abs(x) > 0.1
        # Original logic sampled [-0.15, 0.15] and rejected anything < 0.1.
        # We explicitly pick Left ([-0.15, -0.1]) or Right ([0.1, 0.15]).
        if np.random.rand() < 0.5:
            bottle_xlim = [-0.15, -0.1] # Left
        else:
            bottle_xlim = [0.1, 0.15]   # Right
        
        # Get Safe Pose
        # Checks against Microwave, Skillet, etc. from previous tasks.
        bottle_pose = get_random_safe_pose(
            self,
            xlim=bottle_xlim,
            ylim=[-0.15, -0.05],
            zlim=[0.785],               # Preserving original Z height
            qpos=[0, 0, 1, 0],          # Original orientation
            rotate_rand=True,
            rotate_lim=[0, 0, np.pi / 4], # Original rotation limit
            padding=0.05                # Bottle radius + buffer
        )

        self.bottle = create_actor(
            self,
            pose=bottle_pose,
            modelname="001_bottle",
            convex=True,
            model_id=self.bottle_id,
        )
        self.bottle.set_mass(0.01)

        self.add_prohibit_area(self.bottle, padding=0.05)


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开
        self.together_open_gripper(save_freq=None)

        # Determine which arm to use based on bottle position
        arm_tag = ArmTag("right" if self.bottle.get_pose().p[0] > 0 else "left")

        # Grasp the bottle with specified pre-grasp distance
        self.move(self.grasp_actor(self.bottle, arm_tag=arm_tag, pre_grasp_dis=0.1))

        # Lift the bottle up by 0.2m while rotating to target orientation
        target_quat = [0.707, 0, 0, 0.707]
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1, quat=target_quat))

        # Prepare two shaking orientations by rotating around y-axis
        quat1 = deepcopy(target_quat)
        quat2 = deepcopy(target_quat)
        # First shake rotation (7π/8 around y-axis)
        y_rotation = t3d.euler.euler2quat(0, (np.pi / 8) * 7, 0)
        rotated_q = t3d.quaternions.qmult(y_rotation, quat1)
        quat1 = [-rotated_q[1], rotated_q[0], rotated_q[3], -rotated_q[2]]

        # Second shake rotation (-7π/8 around y-axis)
        y_rotation = t3d.euler.euler2quat(0, -7 * (np.pi / 8), 0)
        rotated_q = t3d.quaternions.qmult(y_rotation, quat2)
        quat2 = [-rotated_q[1], rotated_q[0], rotated_q[3], -rotated_q[2]]

        # Perform shaking motion three times (alternating between two orientations)
        for _ in range(3):
            # Move up with first shaking orientation
            self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.05, quat=quat1))
            # Move down with second shaking orientation
            self.move(self.move_by_displacement(arm_tag=arm_tag, z=-0.05, quat=quat2))

        # Return to original grasp orientation
        self.move(self.move_by_displacement(arm_tag=arm_tag, quat=target_quat))

        self.info["info"] = {
            "{A}": f"001_bottle/base{self.bottle_id}",
            "{a}": str(arm_tag),
        }
        return self.info

    def check_success(self):
        bottle_pose = self.bottle.get_pose().p
        return bottle_pose[2] > 0.8 + self.table_z_bias
