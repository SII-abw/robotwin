from ._base_task import Base_Task
from .utils import *
import sapien
import math


class clear_desktop(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)

    def load_actors(self):

        # --- 内部辅助函数：用于检测2D碰撞 ---
        def check_2d_distance(pose1, pose2, min_dist):
            """检查两个姿态在X-Y平面上的距离是否小于min_dist"""
            dist = np.sqrt((pose1.p[0] - pose2.p[0])**2 + (pose1.p[1] - pose2.p[1])**2)
            return dist < min_dist
        # ------------------------------------

        # --- 定义常量 ---
        min_dist = 0.15       # 物体间的最小2D距离 (来自您的参考代码)
        
        qposes = [[0, 0, 1, 0], [0, 0, 1, 0]]
        xlims = [[-0.2, -0.15], [0.2, 0.15]] 
        ylim_bottle = [-0.15, -0.05]

        # --- 放置 瓶子1 (Left) ---
        # 第一个物体不需要碰撞检测
        bottle_id_1 = np.random.choice([13, 16])
        
        # 1. 生成姿态
        bottle1_pose = rand_pose(
            xlim=xlims[0],
            ylim=ylim_bottle,
            zlim=[0.785],
            rotate_rand=True,
            qpos=qposes[0],
            rotate_lim=(0, 0, 0.4),
        )
        # 2. 创建物体
        self.bottle1 = create_actor(
            scene=self,
            pose=bottle1_pose,
            modelname="001_bottle",
            convex=True,
            model_id=bottle_id_1,
        )
        self.add_prohibit_area(self.bottle1, padding=0.15)

        # --- 放置 瓶子2 (Right) ---
        bottle_id_2 = np.random.choice([13, 16])
        
        # 1. 生成初始姿态
        bottle2_pose = rand_pose(
            xlim=xlims[1],
            ylim=ylim_bottle,
            zlim=[0.785],
            rotate_rand=True,
            qpos=qposes[1],
            rotate_lim=(0, 0, 0.4),
        )
        
        # 2. 碰撞检测：检查是否离 bottle1 太近
        while check_2d_distance(bottle1_pose, bottle2_pose, min_dist):
            # 如果太近，则重新生成姿态
            bottle2_pose = rand_pose(
                xlim=xlims[1],
                ylim=ylim_bottle,
                rotate_rand=True,
                qpos=qposes[1],
                rotate_lim=(0, 0, 0.4),
            )
        
        # 3. 创建物体 (使用检测通过的姿态)
        self.bottle2 = create_actor(
            scene=self,
            pose=bottle2_pose,
            modelname="001_bottle",
            convex=True,
            model_id=bottle_id_2,
        )
        self.add_prohibit_area(self.bottle2, padding=0.15)

        # --- 放置 垃圾桶 ---
        xlim_bin = [-0.03, 0.03] 
        ylim_bin = [-0.1, 0.1]
        
        # 1. 生成初始姿态
        bin_pose = rand_pose(
            xlim=xlim_bin,
            ylim=ylim_bin,
            rotate_rand=False,
            qpos=[0.707, 0.707, 0, 0], 
        )
        
        # 2. 碰撞检测：必须同时检查与 bottle1 和 bottle2 的距离
        while check_2d_distance(bottle1_pose, bin_pose, min_dist) or \
              check_2d_distance(bottle2_pose, bin_pose, min_dist):
            
            # 如果太近，则重新生成姿态
            bin_pose = rand_pose(
                xlim=xlim_bin,
                ylim=ylim_bin,
                rotate_rand=False,
                qpos=[0.707, 0.707, 0, 0], 
            )

        # 3. 创建物体
        self.trash_bin = create_actor(
            scene=self,
            pose=bin_pose,
            modelname="063_tabletrashbin", 
            convex=True,
            model_id=6
        )
        self.add_prohibit_area(self.trash_bin, padding=0.15)
        
        self.delay(4)

    def play_once(self):
        pass

    def check_success(self):
        return False
