from ._base_task import Base_Task
from .utils import *
import sapien, sys, os
from copy import deepcopy

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class put_bottles_dustbin(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(table_xy_bias=[0.3, 0], **kwags)


    def load_actors(self):
        # ==============================================================================
        # 1. Place Dustbin (Static Target)
        # ==============================================================================
        # Static bin placed far left.
        # We place this first so bottles don't accidentally spawn inside it (though unlikely given xlims).
        bin_pose = sapien.Pose([-0.45, 0, 0], [0.5, 0.5, 0.5, 0.5])
        
        self.dustbin = create_actor(
            self, # Use self for wrapper consistency
            pose=bin_pose,
            modelname="011_dustbin",
            convex=True,
            is_static=True,
        )

        self.add_prohibit_area(self.dustbin, padding=0.05)

        # ==============================================================================
        # 2. Place Bottles (Iterative Safety)
        # ==============================================================================
        self.bottles = []
        self.bottle_id = [1, 2, 3]
        self.bottle_num = 3

        # We will loop through and place each bottle.
        # get_random_safe_pose will check against Microwave, Skillet, Dustbin,
        # AND any bottles placed in previous iterations of this loop.
        
        for i in range(self.bottle_num):
            
            # Constraint: [-0.25, 0.3], avoid center if possible or rely on padding.
            # Original code checked abs(x) < 0.05.
            # We can replicate this by randomly picking a side each time, or relying on the safety checker
            # to reject center poses if we add a "virtual" prohibited area at the center.
            # Simpler approach: Randomly choose Left or Right of center for each bottle.
            
            if np.random.rand() < 0.5:
                # Left-ish (but right of dustbin)
                bottle_xlim = [-0.25, -0.06]
            else:
                bottle_xlim = [0.06, 0.3]

            bottle_pose = get_random_safe_pose(
                self,
                xlim=bottle_xlim,
                ylim=[0.03, 0.23],
                qpos=[0.707, 0.707, 0, 0], # Horizontal orientation
                rotate_rand=False,
                padding=0.08 # Bottle radius + buffer
            )

            bottle = create_actor(
                self,
                pose=bottle_pose,
                modelname="114_bottle",
                convex=True,
                model_id=self.bottle_id[i],
            )
            
            self.bottles.append(bottle)
            
            # CRITICAL: Register this bottle immediately so the NEXT bottle
            # in the loop doesn't spawn on top of it.
            self.add_prohibit_area(bottle, padding=0.05)

        # ==============================================================================
        # 3. Finalize
        # ==============================================================================
        # Removed self.delay(2) to speed up init; physics settling handled by executor.
        self.right_middle_pose = [0, 0.0, 0.88, 0, 1, 0, 0]


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开
        self.together_open_gripper(save_freq=None)

        # Sort bottles based on their x and y coordinates
        bottle_lst = sorted(self.bottles, key=lambda x: [x.get_pose().p[0] > 0, x.get_pose().p[1]])

        for i in range(self.bottle_num):
            bottle = bottle_lst[i]
            # Determine which arm to use based on bottle's x position
            arm_tag = ArmTag("left" if bottle.get_pose().p[0] < 0 else "right")

            delta_dis = 0.06

            # Define end position for left arm
            left_end_action = Action("left", "move", [-0.35, -0.1, 0.93, 0.65, -0.25, 0.25, 0.65])

            if arm_tag == "left":
                # Grasp the bottle with left arm
                self.move(self.grasp_actor(bottle, arm_tag=arm_tag, pre_grasp_dis=0.1))
                # Move left arm up
                self.move(self.move_by_displacement(arm_tag, z=0.1))
                # Move left arm to end position
                self.move((ArmTag("left"), [left_end_action]))
            else:
                # Grasp the bottle with right arm while moving left arm to origin
                right_action = self.grasp_actor(bottle, arm_tag=arm_tag, pre_grasp_dis=0.1)
                right_action[1][0].target_pose[2] += delta_dis
                right_action[1][1].target_pose[2] += delta_dis
                self.move(right_action, self.back_to_origin("left"))
                # Move right arm up
                self.move(self.move_by_displacement(arm_tag, z=0.1))
                # Place the bottle at middle position with right arm
                self.move(
                    self.place_actor(
                        bottle,
                        target_pose=self.right_middle_pose,
                        arm_tag=arm_tag,
                        functional_point_id=0,
                        pre_dis=0.0,
                        dis=0.0,
                        is_open=False,
                        constrain="align",
                    ))
                # Grasp the bottle with left arm (adjusted height)
                left_action = self.grasp_actor(bottle, arm_tag="left", pre_grasp_dis=0.1)
                left_action[1][0].target_pose[2] -= delta_dis
                left_action[1][1].target_pose[2] -= delta_dis
                self.move(left_action)
                # Open right gripper
                self.move(self.open_gripper(ArmTag("right")))
                # Move left arm to end position while moving right arm to origin
                self.move((ArmTag("left"), [left_end_action]), self.back_to_origin("right"))
            # Open left gripper
            self.move(self.open_gripper("left"))

        self.info["info"] = {
            "{A}": f"114_bottle/base{self.bottle_id[0]}",
            "{B}": f"114_bottle/base{self.bottle_id[1]}",
            "{C}": f"114_bottle/base{self.bottle_id[2]}",
            "{D}": f"011_dustbin/base0",
        }
        return self.info

    def stage_reward(self):
        taget_pose = [-0.45, 0]
        eps = np.array([0.221, 0.325])
        reward = 0
        reward_step = 1 / 3
        for i in range(self.bottle_num):
            bottle_pose = self.bottles[i].get_pose().p
            if (np.all(np.abs(bottle_pose[:2] - taget_pose) < eps) and bottle_pose[2] > 0.2 and bottle_pose[2] < 0.7):
                reward += reward_step
        return reward

    def check_success(self):
        taget_pose = [-0.45, 0]
        eps = np.array([0.221, 0.325])
        for i in range(self.bottle_num):
            bottle_pose = self.bottles[i].get_pose().p
            if (np.all(np.abs(bottle_pose[:2] - taget_pose) < eps) and bottle_pose[2] > 0.2 and bottle_pose[2] < 0.7):
                continue
            return False
        return True
