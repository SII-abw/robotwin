import sys, os, sapien, math
from ._base_task import Base_Task
from .utils import *
from ._GLOBAL_CONFIGS import *
from copy import deepcopy

# --- 路径修复 (确保能导入 utils 和 code_gen) ---
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose, sample_safe_xy


class place_burger_fries(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)

    # def load_actors(self):
    #     rand_pos_1 = rand_pose(
    #         xlim=[-0.0, 0.0],
    #         ylim=[-0.15, -0.1],
    #         qpos=[0.706527, 0.706483, -0.0291356, -0.0291767],
    #         rotate_rand=True,
    #         rotate_lim=[0, 0, 0],
    #     )
    #     self.tray_id = np.random.choice([0, 1, 2, 3], 1)[0]
    #     self.tray = create_actor(
    #         scene=self,
    #         pose=rand_pos_1,
    #         modelname="008_tray",
    #         convex=True,
    #         model_id=self.tray_id,
    #         scale=(2.0, 2.0, 2.0),
    #         is_static=True,
    #     )
    #     self.tray.set_mass(0.05)

    #     rand_pos_2 = rand_pose(
    #         xlim=[-0.3, -0.25],
    #         ylim=[-0.15, -0.07],
    #         qpos=[0.5, 0.5, 0.5, 0.5],
    #         rotate_rand=True,
    #         rotate_lim=[0, 0, 0],
    #     )
    #     self.object1_id = np.random.choice([0, 1, 2, 3, 4, 5], 1)[0]
    #     self.object1 = create_actor(
    #         scene=self,
    #         pose=rand_pos_2,
    #         modelname="006_hamburg",
    #         convex=True,
    #         model_id=self.object1_id,
    #     )
    #     self.object1.set_mass(0.05)

    #     rand_pos_3 = rand_pose(
    #         xlim=[0.2, 0.3],
    #         ylim=[-0.15, -0.07],
    #         qpos=[1.0, 0.0, 0.0, 0.0],
    #         rotate_rand=True,
    #         rotate_lim=[0, 0, 0],
    #     )
    #     self.object2_id = np.random.choice([0, 1], 1)[0]
    #     self.object2 = create_actor(
    #         scene=self,
    #         pose=rand_pos_3,
    #         modelname="005_french-fries",
    #         convex=True,
    #         model_id=self.object2_id,
    #     )
    #     self.object2.set_mass(0.05)

    #     self.add_prohibit_area(self.tray, padding=0.1)
    #     self.add_prohibit_area(self.object1, padding=0.05)
    #     self.add_prohibit_area(self.object2, padding=0.05)


    def load_actors(self):
        # ==============================================================================
        # 1. Place Tray (The Static Container)
        # ==============================================================================
        self.tray_id = np.random.choice([0, 1, 2, 3])

        # 1.1 Safe Position for Tray
        # We prefer the center (x=0) but must check for collisions (e.g. microwave)
        # Tray is SCALED by 2.0, so it is LARGE. We need a large padding.
        tray_pose = get_random_safe_pose(
            self,
            xlim=[-0.1, 0.1],      # Try to keep it near center
            ylim=[-0.15, -0.05],   # Closer to user
            qpos=[0.707, 0.707, 0, 0], # Standard flat orientation
            rotate_rand=False,     # Keep tray aligned
            padding=0.18           # Large padding (approx 18cm radius) for scale=2.0
        )

        # 1.2 Create Tray
        self.tray = create_actor(
            self,
            pose=tray_pose,
            modelname="008_tray",
            model_id=self.tray_id,
            convex=True,
            scale=(2.0, 2.0, 2.0),
            is_static=True,       # Tray does not move
        )
        self.tray.set_mass(0.05)

        # 1.3 Register Tray as Obstacle
        # Very important so food doesn't spawn *inside* the tray geometry 
        # (unless intended, but usually we pick from table)
        self.add_prohibit_area(self.tray, padding=0.1)

        # ==============================================================================
        # 2. Place Hamburger (Object 1)
        # ==============================================================================
        self.object1_id = np.random.choice([0, 1, 2, 3, 4, 5])
        
        # 2.1 Pick a Side (Left or Right) to avoid the Tray
        # If tray is at 0, we push items further out (>0.2 or <-0.2)
        if np.random.rand() < 0.5:
            ham_xlim = [-0.35, -0.22] # Left
        else:
            ham_xlim = [0.22, 0.35]   # Right

        # 2.2 Safe Position
        ham_pose = get_random_safe_pose(
            self,
            xlim=ham_xlim,
            ylim=[-0.2, -0.05],
            qpos=[0.5, 0.5, 0.5, 0.5], # Original Hamburg orientation
            rotate_rand=True,
            rotate_lim=[0, np.pi/6, 0],
            padding=0.06 
        )

        self.object1 = create_actor(
            self,
            pose=ham_pose,
            modelname="006_hamburg",
            model_id=self.object1_id,
            convex=True,
        )
        self.object1.set_mass(0.05)
        
        self.add_prohibit_area(self.object1, padding=0.05)

        # ==============================================================================
        # 3. Place French Fries (Object 2)
        # ==============================================================================
        self.object2_id = np.random.choice([0, 1])

        # 3.1 Place on the OPPOSITE side of the Hamburger
        if ham_pose.p[0] < 0:
            fries_xlim = [0.22, 0.35]  # Right
        else:
            fries_xlim = [-0.35, -0.22] # Left

        # 3.2 Safe Position
        fries_pose = get_random_safe_pose(
            self,
            xlim=fries_xlim,
            ylim=[-0.2, -0.05],
            qpos=[1.0, 0.0, 0.0, 0.0], # Original Fries orientation
            rotate_rand=True,
            rotate_lim=[0, np.pi/6, 0],
            padding=0.06
        )

        self.object2 = create_actor(
            self,
            pose=fries_pose,
            modelname="005_french-fries",
            model_id=self.object2_id,
            convex=True,
        )
        self.object2.set_mass(0.05)
        
        self.add_prohibit_area(self.object2, padding=0.05)


    def play_once(self):
        self.together_open_gripper(save_freq=None)

        arm_tag_left = ArmTag("left")
        arm_tag_right = ArmTag("right")

        # Dual grasp of hamburg and french fries
        self.move(
            self.grasp_actor(self.object1, arm_tag=arm_tag_left, pre_grasp_dis=0.1),
            self.grasp_actor(self.object2, arm_tag=arm_tag_right, pre_grasp_dis=0.1),
        )

        # Move up before placing
        self.move(
            self.move_by_displacement(arm_tag=arm_tag_left, z=0.1),
            self.move_by_displacement(arm_tag=arm_tag_right, z=0.1),
        )

        # Get target poses from tray for placing
        tray_place_pose_left = self.tray.get_functional_point(0)
        tray_place_pose_right = self.tray.get_functional_point(1)

        # Place hamburg on tray
        self.move(
            self.place_actor(self.object1,
                             arm_tag=arm_tag_left,
                             target_pose=tray_place_pose_left,
                             functional_point_id=0,
                             constrain="free",
                             pre_dis=0.1,
                             pre_dis_axis='fp'), )

        # Move up after placing
        self.move(self.move_by_displacement(arm_tag=arm_tag_left, z=0.08), )

        self.move(
            self.place_actor(self.object2,
                             arm_tag=arm_tag_right,
                             target_pose=tray_place_pose_right,
                             functional_point_id=0,
                             constrain="free",
                             pre_dis=0.1,
                             pre_dis_axis='fp'),
            self.back_to_origin(arm_tag=arm_tag_left),
        )

        self.move(self.move_by_displacement(arm_tag=arm_tag_right, z=0.08))

        self.info['info'] = {
            "{A}": f"006_hamburg/base{self.object1_id}",
            "{B}": f"008_tray/base{self.tray_id}",
            "{C}": f"005_french-fries/{self.object2_id}",
        }
        return self.info

    def check_success(self):
        dis1 = np.linalg.norm(
            self.tray.get_functional_point(0, "pose").p[0:2] - self.object1.get_functional_point(0, "pose").p[0:2])
        dis2 = np.linalg.norm(
            self.tray.get_functional_point(1, "pose").p[0:2] - self.object2.get_functional_point(0, "pose").p[0:2])
        threshold = 0.08
        return dis1 < threshold and dis2 < threshold and self.is_left_gripper_open() and self.is_right_gripper_open()
