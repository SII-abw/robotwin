from ._base_task import Base_Task
from .utils import *
import sapien
import math, sys, os

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class place_object_basket(Base_Task):

    def setup_demo(self, is_test=False, **kwags):
        super()._init_task_env_(**kwags)

    def load_actors(self):
        # ==============================================================================
        # 1. Setup Logic (Arm & Objects)
        # ==============================================================================
        # Restore randomization: Randomly pick Left or Right arm
        tag_index = np.random.randint(0, 2)
        self.arm_tag = ArmTag({0: "left", 1: "right"}[tag_index])

        self.basket_name = "110_basket"
        self.basket_id = np.random.randint(0, 2)

        toycar_dict = {
            "081_playingcards": [0, 1, 2],
            "057_toycar": [0, 1, 2, 3, 4, 5],
        }
        self.object_name = ["081_playingcards", "057_toycar"][np.random.randint(0, 2)]
        self.object_id = toycar_dict[self.object_name][np.random.randint(0, len(toycar_dict[self.object_name]))]

        # ==============================================================================
        # 2. Define Zones based on Arm Tag
        # ==============================================================================
        if self.arm_tag == "left":
            # Arm is Left -> Object on Left, Basket slightly on Right
            basket_xlim = [0.01, 0.04]   # Relaxed slightly from [0.02, 0.02]
            object_xlim = [-0.25, -0.15] # Left side
        else:
            # Arm is Right -> Object on Right, Basket slightly on Left
            basket_xlim = [-0.04, -0.01] # Relaxed slightly from [-0.02, -0.02]
            object_xlim = [0.15, 0.25]   # Right side

        # ==============================================================================
        # 3. Place Basket (Context-Aware)
        # ==============================================================================
        # Check against Microwave, Skillet, etc.
        basket_pose = get_random_safe_pose(
            self,
            xlim=basket_xlim,
            ylim=[-0.08, -0.05],
            qpos=[0.5, 0.5, 0.5, 0.5], # Original basket orientation
            rotate_rand=False,         # Fixed rotation for consistency
            padding=0.08               # Basket radius/width
        )

        self.basket = create_actor(
            self,
            pose=basket_pose,
            modelname=self.basket_name,
            model_id=self.basket_id,
            convex=True,
        )
        self.basket.set_mass(0.5)
        
        self.add_prohibit_area(self.basket, padding=0.05)

        # ==============================================================================
        # 4. Place Object (Context-Aware)
        # ==============================================================================
        # 
        object_pose = get_random_safe_pose(
            self,
            xlim=object_xlim,
            ylim=[-0.1, 0.1],
            qpos=[0.707225, 0.706849, -0.0100455, -0.00982061], # Specific orientation
            rotate_rand=True,
            rotate_lim=[0, np.pi / 6, 0],
            padding=0.05
        )

        self.object = create_actor(
            self,
            pose=object_pose,
            modelname=self.object_name,
            model_id=self.object_id,
            convex=True,
        )
        self.object.set_mass(0.01)

        self.add_prohibit_area(self.object, padding=0.05)
        
        self.start_height = self.basket.get_pose().p[2]


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开
        self.together_open_gripper(save_freq=None)

        # Grasp the toy car
        self.move(self.grasp_actor(self.object, arm_tag=self.arm_tag))

        # Lift the toy car up
        self.move(self.move_by_displacement(arm_tag=self.arm_tag, z=0.15))

        # Get functional points of basket for placing
        f0 = np.array(self.basket.get_functional_point(0))
        f1 = np.array(self.basket.get_functional_point(1))
        place_pose = (f0 if np.linalg.norm(f0[:2] - self.object.get_pose().p[:2])
                      < np.linalg.norm(f1[:2] - self.object.get_pose().p[:2]) else f1)
        place_pose[:2] = f0[:2] if place_pose is f0 else f1[:2]
        place_pose[3:] = (-1, 0, 0, 0) if self.arm_tag == "left" else (0.05, 0, 0, 0.99)

        # Place the toy car in the basket
        self.move(self.place_actor(
            self.object,
            arm_tag=self.arm_tag,
            target_pose=place_pose,
            dis=0.02,
            is_open=False,
        ))

        if not self.plan_success:
            self.plan_success = True  # Try new way
            # Move up and away (recovery motion when plan fails)
            place_pose[0] += -0.15 if self.arm_tag == "left" else 0.15
            place_pose[2] += 0.15
            self.move(self.move_to_pose(arm_tag=self.arm_tag, target_pose=place_pose))

            # Lower down (recovery motion when plan fails)
            place_pose[2] -= 0.05
            self.move(self.move_to_pose(arm_tag=self.arm_tag, target_pose=place_pose))

            # Open gripper to release object
            self.move(self.open_gripper(arm_tag=self.arm_tag))

            # Move arm away and grasp the basket with opposite arm (recovery strategy)
            self.move(
                self.back_to_origin(arm_tag=self.arm_tag),
                self.grasp_actor(self.basket, arm_tag=self.arm_tag.opposite, pre_grasp_dis=0.02),
            )
        else:
            # Open gripper to release object
            self.move(self.open_gripper(arm_tag=self.arm_tag))
            # lift arm up, to avoid collision with the basket
            self.move(self.move_by_displacement(arm_tag=self.arm_tag, z=0.08))
            # Move arm away and grasp the basket with opposite arm
            self.move(
                self.back_to_origin(arm_tag=self.arm_tag),
                self.grasp_actor(self.basket, arm_tag=self.arm_tag.opposite, pre_grasp_dis=0.08),
            )

        # Lift basket a bit after grasping
        self.move(
            self.move_by_displacement(
                arm_tag=self.arm_tag.opposite,
                x=0.05 if self.arm_tag.opposite == "right" else -0.05,
                z=0.05,
            ))

        self.info["info"] = {
            "{A}": f"{self.object_name}/base{self.object_id}",
            "{B}": f"{self.basket_name}/base{self.basket_id}",
            "{a}": str(self.arm_tag),
            "{b}": str(self.arm_tag.opposite),
        }
        return self.info

    def check_success(self):
        toy_p = self.object.get_pose().p
        basket_p = self.basket.get_pose().p
        basket_axis = (self.basket.get_pose().to_transformation_matrix()[:3, :3] @ np.array([[0, 1, 0]]).T)
        return (basket_p[2] - self.start_height > 0.02 and np.dot(basket_axis.reshape(3), [0, 0, 1]) > 0.5
                and np.sum(np.sqrt((toy_p - basket_p)**2)) < 0.15)
