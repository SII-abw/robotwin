from ._base_task import Base_Task
from .utils import *
import sapien, sys, os
from copy import deepcopy

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose



class dump_bin_bigbin(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(table_xy_bias=[0.3, 0], **kwags)

    def load_actors(self):
        # ==============================================================================
        # 1. Place Large Dustbin (Static Goal)
        # ==============================================================================
        # This is on the far left, usually safe, but good to be explicit.
        self.dustbin = create_actor(
            self,
            pose=sapien.Pose([-0.45, 0, 0], [0.5, 0.5, 0.5, 0.5]),
            modelname="011_dustbin",
            convex=True,
            is_static=True,
        )

        # ==============================================================================
        # 2. Place Deskbin (Movable Object)
        # ==============================================================================
        self.deskbin_id = np.random.choice([0, 3, 7, 8, 9, 10])

        # Constraint: Avoid center (abs(x) < 0.05)
        # Explicitly pick Left or Right side
        if np.random.rand() < 0.5:
            bin_xlim = [-0.2, -0.05]
        else:
            bin_xlim = [0.05, 0.2]

        # Get Safe Position
        # Checks against Microwave, Skillet, etc.
        deskbin_pose = get_random_safe_pose(
            self,
            xlim=bin_xlim,
            ylim=[-0.2, -0.05],
            qpos=[0.651892, 0.651428, 0.274378, 0.274584], # Original skewed rotation
            rotate_rand=True,
            rotate_lim=[0, np.pi / 8.5, 0],
            padding=0.08 # Approx 8cm radius
        )

        self.deskbin = create_actor(
            self,
            pose=deskbin_pose,
            modelname="063_tabletrashbin",
            model_id=self.deskbin_id,
            convex=True,
        )

        # Register Deskbin as Obstacle
        self.add_prohibit_area(self.deskbin, padding=0.04)

        # ==============================================================================
        # 3. Place Garbage Spheres (Inside Deskbin)
        # ==============================================================================
        self.garbage_num = 5
        self.sphere_lst = []
        
        # We spawn these relative to the SAFE deskbin_pose we just found
        for i in range(self.garbage_num):
            sphere_pose = sapien.Pose(
                [
                    deskbin_pose.p[0] + np.random.rand() * 0.02 - 0.01,
                    deskbin_pose.p[1] + np.random.rand() * 0.02 - 0.01,
                    0.78 + i * 0.005, # Stacked slightly upwards
                ],
                [1, 0, 0, 0],
            )
            
            # TODO: Note: create_sphere uses 'self.scene' usually, but if your utils 
            # expect 'self' (the env), use 'self'. Keeping 'self.scene' as per your snippet 
            # assuming 'create_sphere' is different from 'create_actor'. 
            # If create_sphere is a wrapper like create_actor, pass 'self'.
            sphere = create_sphere(
                self,  # Changed to 'self' to match other tasks, revert to self.scene if needed
                pose=sphere_pose,
                radius=0.008,
                color=[1, 0, 0],
                name="garbage",
            )
            self.sphere_lst.append(sphere)
            
            # Set low mass for garbage
            sphere.find_component_by_type(sapien.physx.PhysxRigidDynamicComponent).mass = 0.0001

        # ==============================================================================
        # 4. Define Actions & Targets
        # ==============================================================================
        # Reserve the dumping area
        self.prohibited_area.append([-0.2, -0.2, 0.2, 0.2])
        
        self.middle_pose = [0, -0.1, 0.741 + self.table_z_bias, 1, 0, 0, 0]

        action_lst = [
            Action(
                ArmTag('left'),
                "move",
                [-0.45, -0.05, 1.05, -0.694654, -0.178228, 0.165979, -0.676862],
            ),
            Action(
                ArmTag('left'),
                "move",
                [
                    -0.45,
                    -0.05 - np.random.rand() * 0.02,
                    1.05 - np.random.rand() * 0.02,
                    -0.694654,
                    -0.178228,
                    0.165979,
                    -0.676862,
                ],
            ),
        ]
        self.pour_actions = (ArmTag('left'), action_lst)


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开，取决于你的 robot 定义
        self.together_open_gripper(save_freq=None)

        # Get deskbin's current position
        deskbin_pose = self.deskbin.get_pose().p
        # Determine which arm to use for grasping based on deskbin's position
        grasp_deskbin_arm_tag = ArmTag("left" if deskbin_pose[0] < 0 else "right")
        # Always use left arm for placing
        place_deskbin_arm_tag = ArmTag("left")

        if grasp_deskbin_arm_tag == "right":
            # Grasp the deskbin with right arm
            self.move(
                self.grasp_actor(
                    self.deskbin,
                    arm_tag=grasp_deskbin_arm_tag,
                    pre_grasp_dis=0.08,
                    contact_point_id=3,
                ))
            # Lift the deskbin up
            self.move(self.move_by_displacement(grasp_deskbin_arm_tag, z=0.08, move_axis="arm"))
            # Place the deskbin at target pose
            self.move(
                self.place_actor(
                    self.deskbin,
                    target_pose=self.middle_pose,
                    arm_tag=grasp_deskbin_arm_tag,
                    pre_dis=0.08,
                    dis=0.01,
                ))
            # Move arm up after placing
            self.move(self.move_by_displacement(grasp_deskbin_arm_tag, z=0.1, move_axis="arm"))
            # Return right arm to origin while simultaneously grasping with left arm
            self.move(
                self.back_to_origin(grasp_deskbin_arm_tag),
                self.grasp_actor(
                    self.deskbin,
                    arm_tag=place_deskbin_arm_tag,
                    pre_grasp_dis=0.08,
                    contact_point_id=1,
                ),
            )
        else:
            # If deskbin is on left side, directly grasp with left arm
            self.move(
                self.grasp_actor(
                    self.deskbin,
                    arm_tag=place_deskbin_arm_tag,
                    pre_grasp_dis=0.08,
                    contact_point_id=1,
                ))

        # Lift the deskbin with left arm
        self.move(self.move_by_displacement(arm_tag=place_deskbin_arm_tag, z=0.08, move_axis="arm"))
        # Perform shaking motion 3 times
        for i in range(3):
            self.move(self.pour_actions)
        # Delay for 6 seconds
        self.delay(6)

        self.info["info"] = {"{A}": f"063_tabletrashbin/base{self.deskbin_id}"}
        return self.info

    def check_success(self):
        deskbin_pose = self.deskbin.get_pose().p
        if deskbin_pose[2] < 1:
            return False
        for i in range(self.garbage_num):
            pose = self.sphere_lst[i].get_pose().p
            if pose[2] >= 0.13 and pose[2] <= 0.25:
                continue
            return False
        return True
