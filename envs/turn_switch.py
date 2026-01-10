import sys, os
from ._base_task import Base_Task
from .utils import *

# --- 1. 路径修复 (确保能导入 utils 和 code_gen) ---
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose

class turn_switch(Base_Task):

    def setup_demo(self, is_test=False, **kwargs):
        super()._init_task_env_(**kwargs)

    # def load_actors(self):
    #     self.model_name = "056_switch"
    #     self.model_id = np.random.randint(0, 8)
    #     self.switch = rand_create_sapien_urdf_obj(
    #         scene=self,
    #         modelname=self.model_name,
    #         modelid=self.model_id,
    #         xlim=[-0.25, 0.25],
    #         ylim=[0.0, 0.1],
    #         zlim=[0.81, 0.84],
    #         rotate_rand=True,
    #         rotate_lim=[0, 0, np.pi / 4],
    #         qpos=[0.704141, 0, 0, 0.71006],
    #         fix_root_link=True,
    #     )
    #     self.prohibited_area.append([-0.4, -0.2, 0.4, 0.2])


    def load_actors(self):
        self.model_name = "056_switch"
        self.model_id = np.random.randint(0, 8)

        # 1. [Context-Aware] 获取安全位置
        # 这个函数会自动检查是否与之前的任务（如果有）发生冲突
        switch_pose = get_random_safe_pose(
            self,
            xlim=[-0.25, 0.25],
            ylim=[0.0, 0.1],
            zlim=[0.81, 0.84],
            qpos=[0.704141, 0, 0, 0.71006], # 保持原有的基础朝向
            rotate_rand=True,
            rotate_lim=[0, 0, np.pi / 4],   # Z轴随机旋转
            padding=0.05
        )

        # 2. 创建物体 (使用计算好的 safe pose)
        # 注意：这里我们回退到基础的 create_sapien_urdf_obj，因为 Pose 已经算好了
        self.switch = create_sapien_urdf_obj(
            scene=self,
            pose=switch_pose,
            modelname=self.model_name,
            modelid=self.model_id,
            fix_root_link=True,
        )

        # 3. [关键] 注册禁区
        # padding=0.15 保证后面的任务（如鼠标垫）不会生成得太靠近开关
        self.add_prohibit_area(self.switch, padding=0.05)
        print(f"   -> [Context-Aware] switch_pose at {switch_pose.p}, switch at {switch_pose.p}")


    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开，取决于你的 robot 定义
        # print(f"\nLeft Right Gripper Init Val: {self.robot.get_left_gripper_val()}, {self.robot.get_right_gripper_val()}")
        self.together_open_gripper(save_freq=None)
        # print(f"Left Right Gripper Init Val: {self.robot.get_left_gripper_val()}, {self.robot.get_right_gripper_val()}\n")
        switch_pose = self.switch.get_pose()
        face_dir = -switch_pose.to_transformation_matrix()[:3, 0]
        arm_tag = ArmTag("right" if face_dir[0] > 0 else "left")

        # close gripper
        self.move(self.close_gripper(arm_tag=arm_tag, pos=0))
        # move the gripper to turn off the switch
        self.move(self.grasp_actor(self.switch, arm_tag=arm_tag, pre_grasp_dis=0.04))

        self.info["info"] = {"{A}": f"056_switch/base{self.model_id}", "{a}": str(arm_tag)}
        return self.info

    def check_success(self):
        limit = self.switch.get_qlimits()[0]
        return self.switch.get_qpos()[0] >= limit[1] - 0.05
