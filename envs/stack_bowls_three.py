from ._base_task import Base_Task
from .utils import *
import sapien
import math, sys, os

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class stack_bowls_three(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)

    def load_actors(self):
        # ==============================================================================
        # 1. Define & Protect Target Zone
        # ==============================================================================
        # Original logic prohibited distance to [0, -0.1] < 0.13 (sqrt(0.0169)).
        # We also need to prohibit the specific target area requested: [-0.1, -0.15, 0.1, -0.05]
        
        target_center = [0, -0.1]
        self.prohibited_area.append([
            target_center[0] - 0.1, target_center[1] - 0.1,
            target_center[0] + 0.1, target_center[1] + 0.1
        ])
        
        # Explicit target zone as requested
        self.prohibited_area.append([-0.1, -0.15, 0.1, -0.05])

        # ==============================================================================
        # 2. Place 3 Bowls (Iterative Safety)
        # ==============================================================================
        self.bowls = []
        # We need to sort them later, so we store the actors first
        
        for i in range(3):
            # Constraint: Avoid center (abs(x) < 0.09).
            # We randomly pick Left or Right side for each bowl.
            if np.random.rand() < 0.5:
                # Left side
                bowl_xlim = [-0.3, -0.1]
            else:
                # Right side
                bowl_xlim = [0.1, 0.3]

            # Checks against Microwave, Skillet, Target Zone, and previous bowls
            bowl_pose = get_random_safe_pose(
                self,
                xlim=bowl_xlim,
                ylim=[-0.15, 0.15],
                qpos=[0.5, 0.5, 0.5, 0.5], # Original orientation
                rotate_rand=False,
                padding=0.08 # Bowl radius + buffer
            )

            bowl = create_actor(
                self,
                pose=bowl_pose,
                modelname="002_bowl",
                model_id=3,
                convex=True
            )
            
            self.bowls.append(bowl)

            # CRITICAL: Register immediately so the next bowl avoids this one
            self.add_prohibit_area(bowl, padding=0.03)

        # ==============================================================================
        # 3. Sort & Assign
        # ==============================================================================
        # Sort by Y-coordinate as per original logic (back to front)
        self.bowls.sort(key=lambda x: x.get_pose().p[1])

        self.bowl1 = self.bowls[0]
        self.bowl2 = self.bowls[1]
        self.bowl3 = self.bowls[2]

        # ==============================================================================
        # 4. Finalize
        # ==============================================================================
        # Target pose for stacking/sorting
        z_bias = getattr(self, 'table_z_bias', 0)
        self.bowl1_target_pose = np.array([0, -0.1, 0.76 + z_bias])
        self.quat_of_target_pose = [0, 0.707, 0.707, 0]


    def move_bowl(self, actor, target_pose):
        actor_pose = actor.get_pose().p
        arm_tag = ArmTag("left" if actor_pose[0] < 0 else "right")

        if self.las_arm is None or arm_tag == self.las_arm:
            self.move(
                self.grasp_actor(
                    actor,
                    arm_tag=arm_tag,
                    contact_point_id=[0, 2][int(arm_tag == "left")],
                    pre_grasp_dis=0.1,
                ))
        else:
            self.move(
                self.grasp_actor(
                    actor,
                    arm_tag=arm_tag,
                    contact_point_id=[0, 2][int(arm_tag == "left")],
                    pre_grasp_dis=0.1,
                ),  # arm_tag
                self.back_to_origin(arm_tag=arm_tag.opposite),  # arm_tag.opposite
            )
        self.move(self.move_by_displacement(arm_tag, z=0.1))
        self.move(
            self.place_actor(
                actor,
                target_pose=target_pose.tolist() + self.quat_of_target_pose,
                arm_tag=arm_tag,
                functional_point_id=0,
                pre_dis=0.09,
                dis=0,
                constrain="align",
            ))
        self.move(self.move_by_displacement(arm_tag, z=0.09))
        self.las_arm = arm_tag
        return arm_tag

    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开
        self.together_open_gripper(save_freq=None)

        # Initialize last arm used to None
        self.las_arm = None

        # Move bowl1 to position [0, -0.1, 0.76]
        self.move_bowl(self.bowl1, self.bowl1_target_pose)
        # Move bowl2 to be 0.05m above bowl1's position
        self.move_bowl(self.bowl2, self.bowl1.get_pose().p + [0, 0, 0.05])
        # Move bowl3 to be 0.05m above bowl2's position
        self.move_bowl(self.bowl3, self.bowl2.get_pose().p + [0, 0, 0.05])

        self.info["info"] = {"{A}": f"002_bowl/base3"}
        return self.info

    def check_success(self):
        bowl1_pose = self.bowl1.get_pose().p
        bowl2_pose = self.bowl2.get_pose().p
        bowl3_pose = self.bowl3.get_pose().p
        bowl1_pose, bowl2_pose, bowl3_pose = sorted([bowl1_pose, bowl2_pose, bowl3_pose], key=lambda x: x[2])
        target_height = [
            0.74 + self.table_z_bias,
            0.77 + self.table_z_bias,
            0.81 + self.table_z_bias,
        ]
        eps = 0.02
        eps2 = 0.04
        return (np.all(abs(bowl1_pose[:2] - bowl2_pose[:2]) < eps2)
                and np.all(abs(bowl2_pose[:2] - bowl3_pose[:2]) < eps2)
                and np.all(np.array([bowl1_pose[2], bowl2_pose[2], bowl3_pose[2]]) - target_height < eps)
                and self.is_left_gripper_open() and self.is_right_gripper_open())
