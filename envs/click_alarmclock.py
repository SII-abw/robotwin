from copy import deepcopy
from ._base_task import Base_Task
from .utils import *
import sapien
import math, sys, os

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class click_alarmclock(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)


    def load_actors(self):
        # ==============================================================================
        # 1. Place Alarm Clock (Context-Aware)
        # ==============================================================================
        self.alarmclock_id = np.random.choice([1, 3])

        # Constraint: Avoid the center (abs(x) < 0.05)
        # We handle this efficiently by picking a side first rather than looping.
        if np.random.rand() < 0.5:
            target_xlim = [-0.25, -0.05] # Left side
        else:
            target_xlim = [0.05, 0.25]   # Right side

        # This prevents the alarm from spawning inside the Microwave or Skillet
        alarm_pose = get_random_safe_pose(
            self,
            xlim=target_xlim,
            ylim=[-0.2, 0.0],
            qpos=[0.5, 0.5, 0.5, 0.5], # Original base orientation
            rotate_rand=True,
            rotate_lim=[0, 3.14, 0],   # Original rotation limit (full Z rotation)
            padding=0.08 # Alarm clock is roughly 10-15cm wide, so 8cm padding is safe
        )

        self.alarm = create_actor(
            self, # Remember: 'self' is the env instance here
            pose=alarm_pose,
            modelname="046_alarm-clock",
            model_id=self.alarmclock_id,
            convex=True,
            is_static=True, # Original logic kept it static
        )

        # Register as Obstacle for any future tasks
        self.add_prohibit_area(self.alarm, padding=0.05)


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开，取决于你的 robot 定义
        self.together_open_gripper(save_freq=None)

        # Determine which arm to use based on alarm clock's position (right if positive x, left otherwise)
        arm_tag = ArmTag("right" if self.alarm.get_pose().p[0] > 0 else "left")

        # Move arm to grasp position and close gripper to pick up the alarm clock
        self.move((
            ArmTag(arm_tag),
            [
                Action(
                    arm_tag,
                    "move",
                    self.get_grasp_pose(self.alarm, pre_dis=0.1, contact_point_id=0, arm_tag=arm_tag)[:3] +
                    [0.5, -0.5, 0.5, 0.5],
                ),
                Action(arm_tag, "close", target_gripper_pos=0.0),
            ],
        ))

        # Move the alarm clock downward slightly
        self.move(self.move_by_displacement(arm_tag, z=-0.065))
        # Check if the action was successful
        self.check_success()

        # Move the alarm clock back up to original height
        self.move(self.move_by_displacement(arm_tag, z=0.065))
        # Check if the action was successful
        self.check_success()

        # Record information about the objects and arm used
        self.info["info"] = {
            "{A}": f"046_alarm-clock/base{self.alarmclock_id}",
            "{a}": str(arm_tag),
        }
        return self.info

    def check_success(self):
        if self.stage_success_tag:
            return True
        alarm_pose = self.alarm.get_contact_point(0)[:3]
        positions = self.get_gripper_actor_contact_position("046_alarm-clock")
        eps = [0.03, 0.03]
        for position in positions:
            if (np.all(np.abs(position[:2] - alarm_pose[:2]) < eps) and abs(position[2] - alarm_pose[2]) < 0.03):
                self.stage_success_tag = True
                return True
        return False
