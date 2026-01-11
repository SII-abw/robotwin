from ._base_task import Base_Task
from .utils import *
import sapien, sys, os

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class place_container_plate(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)

    def load_actors(self):
        # ==============================================================================
        # 1. Place Container (Bowl or Cup)
        # ==============================================================================
        id_list = {"002_bowl": [1, 2, 3, 5], "021_cup": [1, 2, 3, 4, 5, 6, 7]}
        self.actor_name = np.random.choice(["002_bowl", "021_cup"])
        self.container_id = np.random.choice(id_list[self.actor_name])

        # Constraint: abs(x) > 0.2
        # We explicitly pick a side (Left or Right) to satisfy this efficiently.
        if np.random.rand() < 0.5:
            cont_xlim = [-0.28, -0.2] # Left Side
        else:
            cont_xlim = [0.2, 0.28]   # Right Side

        # Get Safe Pose
        # Checks against Microwave, Skillet, etc.
        container_pose = get_random_safe_pose(
            self,
            xlim=cont_xlim,
            ylim=[-0.1, 0.05],
            qpos=[0.5, 0.5, 0.5, 0.5], # Original orientation
            rotate_rand=False,
            padding=0.08               # Bowl/Cup radius + buffer
        )

        self.container = create_actor(
            self,
            pose=container_pose,
            modelname=self.actor_name,
            model_id=self.container_id,
            convex=True,
        )

        self.add_prohibit_area(self.container, padding=0.05)

        # ==============================================================================
        # 2. Place Plate (Target)
        # ==============================================================================
        # Logic: If container is Right (>0), plate is slightly Right of center (0.05).
        #        If container is Left (<0), plate is slightly Left of center (-0.05).
        # This keeps the plate roughly aligned with the container but closer to the robot.
        
        center_offset = 0.05 if container_pose.p[0] > 0 else -0.05
        
        # Get Safe Pose for Plate
        plate_pose = get_random_safe_pose(
            self,
            xlim=[center_offset - 0.03, center_offset + 0.03], # Narrow range around offset
            ylim=[-0.15, -0.1],
            qpos=[0.5, 0.5, 0.5, 0.5],
            rotate_rand=False,
            padding=0.1 # Plate is wide, needs generous padding
        )

        self.plate_id = 0
        self.plate = create_actor(
            self,
            pose=plate_pose,
            modelname="003_plate",
            scale=[0.025, 0.025, 0.025], # Preserving original scale
            is_static=True,
            convex=True,
        )

        self.add_prohibit_area(self.plate, padding=0.05)

    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开
        self.together_open_gripper(save_freq=None)

        # Get container's position to determine which arm to use
        container_pose = self.container.get_pose().p
        # Select arm based on container's x position (right if positive, left if negative)
        arm_tag = ArmTag("right" if container_pose[0] > 0 else "left")

        # Grasp the container using selected arm with specific contact point
        self.move(
            self.grasp_actor(
                self.container,
                arm_tag=arm_tag,
                contact_point_id=[0, 2][int(arm_tag == "left")],
                pre_grasp_dis=0.1,
            ))
        # Lift the container up by 0.1m along z-axis
        self.move(self.move_by_displacement(arm_tag, z=0.1, move_axis="arm"))

        # Place the container onto the plate's functional point
        self.move(
            self.place_actor(
                self.container,
                target_pose=self.plate.get_functional_point(0),
                arm_tag=arm_tag,
                functional_point_id=0,
                pre_dis=0.12,
                dis=0.03,
            ))
        # Move the arm up by 0.1m after placing
        self.move(self.move_by_displacement(arm_tag, z=0.08, move_axis="arm"))

        # Record information about the objects and arm used
        self.info["info"] = {
            "{A}": f"003_plate/base{self.plate_id}",
            "{B}": f"{self.actor_name}/base{self.container_id}",
            "{a}": str(arm_tag),
        }
        return self.info

    def check_success(self):
        container_pose = self.container.get_pose().p
        target_pose = self.plate.get_pose().p
        eps = np.array([0.05, 0.05, 0.03])
        return (np.all(abs(container_pose[:3] - target_pose) < eps) and self.is_left_gripper_open()
                and self.is_right_gripper_open())
