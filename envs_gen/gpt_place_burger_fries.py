
from envs._base_task import Base_Task
from envs.place_burger_fries import place_burger_fries
from envs.utils import *
import sapien

class gpt_place_burger_fries(place_burger_fries):
    def play_once(self):
        tgt_object_hamburg = self.object1
        tgt_object_fries = self.object2
        target_tray = self.tray
        pre_grasp_dis = 0.1
        grasp_dis = 0
        contact_point_id_grasp = None
        move_by_displacement_z_grasp = 0.1
        move_by_displacement_z_place = 0.08
        target_func_point_id_hamburg = 0
        target_func_point_id_fries = 1
        functional_point_id_hamburg = 0
        functional_point_id_fries = 0
        place_pre_dis = 0.1
        place_dis = 0.02
        arm_tag_left = ArmTag("left")
        arm_tag_right = ArmTag("right")

        # Dual grasp of hamburg and french fries
        self.move(
            self.grasp_actor(tgt_object_hamburg, arm_tag=arm_tag_left, pre_grasp_dis=pre_grasp_dis),
            self.grasp_actor(tgt_object_fries, arm_tag=arm_tag_right, pre_grasp_dis=pre_grasp_dis),
        )

        # Move up before placing
        self.move(
            self.move_by_displacement(arm_tag=arm_tag_left, z=move_by_displacement_z_grasp),
            self.move_by_displacement(arm_tag=arm_tag_right, z=move_by_displacement_z_grasp),
        )

        # Get target poses from tray for placing
        tray_place_pose_left = target_tray.get_functional_point(target_func_point_id_hamburg)
        tray_place_pose_right = target_tray.get_functional_point(target_func_point_id_fries)

        # Place hamburg on tray
        self.move(
            self.place_actor(tgt_object_hamburg,
                             arm_tag=arm_tag_left,
                             target_pose=tray_place_pose_left,
                             functional_point_id=functional_point_id_hamburg,
                             constrain="free",
                             pre_dis=place_pre_dis,
                             pre_dis_axis='fp'), )

        # Move up after placing
        self.move(self.move_by_displacement(arm_tag=arm_tag_left, z=move_by_displacement_z_place), )

        self.move(
            self.place_actor(tgt_object_fries,
                             arm_tag=arm_tag_right,
                             target_pose=tray_place_pose_right,
                             functional_point_id=functional_point_id_fries,
                             constrain="free",
                             pre_dis=place_pre_dis,
                             pre_dis_axis='fp'),
            self.back_to_origin(arm_tag=arm_tag_left),
        )

        self.move(self.move_by_displacement(arm_tag=arm_tag_right, z=move_by_displacement_z_place))

        self.info['info'] = {
            "{A}": f"006_hamburg/base{self.object1_id}",
            "{B}": f"008_tray/base{self.tray_id}",
            "{C}": f"005_french-fries/{self.object2_id}",
        }
        return self.info
