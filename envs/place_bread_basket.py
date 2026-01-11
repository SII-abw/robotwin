from ._base_task import Base_Task
from .utils import *
import sapien
import math, sys, os
from copy import deepcopy
import numpy as np

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class place_bread_basket(Base_Task):

    def setup_demo(self, **kwargs):
        super()._init_task_env_(**kwargs)

    def load_actors(self):
        # ==============================================================================
        # 1. Place Breadbasket (Center-Front)
        # ==============================================================================
        # Original code forced it to [0.0, -0.2]. We keep it close to that but safe.
        self.basket_id = np.random.choice([0, 1, 2, 3, 4])
        
        basket_pose = get_random_safe_pose(
            self,
            xlim=[-0.02, 0.02],    # Very narrow X range (Center)
            ylim=[-0.22, -0.18],   # Narrow Y range (Front)
            qpos=[0.5, 0.5, 0.5, 0.5], # Original orientation
            rotate_rand=True,
            rotate_lim=[0, 3.14, 0],
            padding=0.1            # Basket is large
        )

        self.breadbasket = create_actor(
            self,
            pose=basket_pose,
            modelname="076_breadbasket",
            model_id=self.basket_id,
            convex=True,
        )
        
        self.add_prohibit_area(self.breadbasket, padding=0.05)

        # ==============================================================================
        # 2. Place 2 Pieces of Bread (Opposite Sides)
        # ==============================================================================
        self.bread = []
        self.bread_id = []
        
        # We will place one bread on the LEFT and one on the RIGHT.
        # This satisfies "abs(x) > 0.15" AND "distance between breads" automatically.
        sides = ["left", "right"]
        np.random.shuffle(sides) # Randomize which side gets processed first (optional)

        for i, side in enumerate(sides):
            # Define safe zones away from the center basket
            if side == "left":
                # Original constraint abs(x) > 0.15 means x < -0.15
                current_xlim = [-0.27, -0.18]
            else:
                # x > 0.15
                current_xlim = [0.18, 0.27]

            # get_random_safe_pose checks against: Microwave, Skillet, Basket, and Bread[0]
            bread_pose = get_random_safe_pose(
                self,
                xlim=current_xlim,
                ylim=[-0.2, 0.05],
                qpos=[0.707, 0.707, 0.0, 0.0],
                rotate_rand=True,
                rotate_lim=[0, np.pi / 4, 0],
                padding=0.06 # Bread size
            )

            id_list = [0, 1, 3, 5, 6]
            b_id = np.random.choice(id_list)
            self.bread_id.append(b_id)

            bread_actor = create_actor(
                self,
                pose=bread_pose,
                modelname="075_bread",
                convex=True,
                model_id=b_id,
            )
            self.bread.append(bread_actor)

            self.add_prohibit_area(bread_actor, padding=0.03)


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开
        self.together_open_gripper(save_freq=None)

        def remove_bread(id, num):
            arm_tag = ArmTag("right" if self.bread[id].get_pose().p[0] > 0 else "left")

            # Grasp the bread
            self.move(self.grasp_actor(self.bread[id], arm_tag=arm_tag, pre_grasp_dis=0.07))
            # Move up a little
            self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1, move_axis="arm"))

            # Get bread basket's functional point as target pose
            breadbasket_pose = self.breadbasket.get_functional_point(0)
            # Place the bread into the bread basket
            self.move(
                self.place_actor(
                    self.bread[id],
                    arm_tag=arm_tag,
                    target_pose=breadbasket_pose,
                    constrain="free",
                    pre_dis=0.12,
                ))
            if num == 0:
                # Move up further after placing first bread
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.15, move_axis="arm"))
            else:
                # Open gripper to place the second bread
                self.move(self.open_gripper(arm_tag=arm_tag))

        def remove():
            # Determine which bread is on the left
            id = 0 if self.bread[0].get_pose().p[0] < 0 else 1

            # Simultaneously grasp both breads with dual arms
            self.move(
                self.grasp_actor(self.bread[id], arm_tag="left", pre_grasp_dis=0.05),
                self.grasp_actor(self.bread[id ^ 1], arm_tag="right", pre_grasp_dis=0.07),
            )

            # Lift both arms slightly after grasping
            self.move(
                self.move_by_displacement(arm_tag="left", z=0.05, move_axis="arm"),
                self.move_by_displacement(arm_tag="right", z=0.05, move_axis="arm"),
            )

            breadbasket_pose = self.breadbasket.get_functional_point(0)
            # Place first bread into the basket using left arm
            self.move(
                self.place_actor(
                    self.bread[id],
                    arm_tag="left",
                    target_pose=breadbasket_pose,
                    constrain="free",
                    pre_dis=0.13,
                ))
            # Move left arm up a little
            self.move(self.move_by_displacement(arm_tag="left", z=0.1, move_axis="arm"))

            # Move left arm away while placing second bread with right arm, avoiding collision
            self.move(
                self.back_to_origin(arm_tag="left"),
                self.place_actor(
                    self.bread[id ^ 1],
                    arm_tag="right",
                    target_pose=breadbasket_pose,
                    constrain="free",
                    pre_dis=0.13,
                    dis=0.05,  # Move right arm slightly away to avoid collision
                ),
            )

        arm_info = None
        # Check if there's only one bread or both are on the same side
        if (len(self.bread) <= 1 or (self.bread[0].get_pose().p[0] * self.bread[1].get_pose().p[0]) > 0):
            if len(self.bread) == 1:
                # Handle single bread case
                remove_bread(0, 0)
                arm_info = "left" if self.bread[0].get_pose().p[0] < 0 else "right"
            else:
                # When two breads are present but on the same side, pick the front one first
                id = (0 if self.bread[0].get_pose().p[1] < self.bread[1].get_pose().p[1] else 1)
                arm_info = "left" if self.bread[0].get_pose().p[0] < 0 else "right"
                remove_bread(id, 0)
                remove_bread(id ^ 1, 1)
        else:
            # Dual-arm removal when breads are on opposite sides
            remove()
            arm_info = "dual"

        self.info["info"] = {
            "{A}": f"076_breadbasket/base{self.basket_id}",
            "{B}": f"075_bread/base{self.bread_id[0]}",
            "{a}": arm_info,
        }
        if len(self.bread) == 2:
            self.info["info"]["{C}"] = f"075_bread/base{self.bread_id[1]}"

        return self.info

    def check_success(self):
        breadbasket_pose = self.breadbasket.get_pose().p
        eps1 = 0.05
        check = True
        for i in range(len(self.bread)):
            pose = self.bread[i].get_pose().p
            if np.all(abs(pose[:2] - breadbasket_pose[:2]) < np.array([eps1, eps1])) and (pose[2]
                                                                                          > 0.73 + self.table_z_bias):
                continue
            else:
                check = False

        return (check and self.robot.is_left_gripper_open() and self.robot.is_right_gripper_open())
