import sys, os, sapien, math, glob
from ._base_task import Base_Task
from .utils import *
import transforms3d as t3d


# --- 路径修复 (确保能导入 utils 和 code_gen) ---
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose, sample_safe_xy


class place_bread_skillet(Base_Task):

    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags, table_static=False)

    # def load_actors(self):
    #     id_list = [0, 1, 3, 5, 6]
    #     self.bread_id = np.random.choice(id_list)
    #     rand_pos = rand_pose(
    #         xlim=[-0.28, 0.28],
    #         ylim=[-0.2, 0.05],
    #         qpos=[0.707, 0.707, 0.0, 0.0],
    #         rotate_rand=True,
    #         rotate_lim=[0, np.pi / 4, 0],
    #     )
    #     while abs(rand_pos.p[0]) < 0.2: # rejecting positions inside the center gap ($|x| < 0.2$)
    #         rand_pos = rand_pose(
    #             xlim=[-0.28, 0.28],
    #             ylim=[-0.2, 0.05],
    #             qpos=[0.707, 0.707, 0.0, 0.0],
    #             rotate_rand=True,
    #             rotate_lim=[0, np.pi / 4, 0],
    #         )
    #     self.bread = create_actor(
    #         self,
    #         pose=rand_pos,
    #         modelname="075_bread",
    #         model_id=self.bread_id,
    #         convex=True,
    #     )

    #     xlim = [0.15, 0.25] if rand_pos.p[0] < 0 else [-0.25, -0.15]
    #     self.model_id_list = [0, 1, 2, 3]
    #     self.skillet_id = np.random.choice(self.model_id_list)
    #     rand_pos = rand_pose(
    #         xlim=xlim,
    #         ylim=[-0.2, 0.05],
    #         qpos=[0, 0, 0.707, 0.707],
    #         rotate_rand=True,
    #         rotate_lim=[0, np.pi / 6, 0],
    #     )
    #     self.skillet = create_actor(
    #         self,
    #         pose=rand_pos,
    #         modelname="106_skillet",
    #         model_id=self.skillet_id,
    #         convex=True,
    #     )

    #     self.bread.set_mass(0.001)
    #     self.skillet.set_mass(0.01)
    #     self.add_prohibit_area(self.bread, padding=0.03)
    #     self.add_prohibit_area(self.skillet, padding=0.05)

    # def load_actors(self):
    #     # ==============================================================================
    #     # 1. Place Bread (Context-Aware)
    #     # ==============================================================================
    #     id_list = [0, 1, 3, 5, 6]
    #     self.bread_id = np.random.choice(id_list)

    #     # Constraint: Bread must be |x| > 0.2 (leave hole in middle)
    #     # Instead of a while loop, we pick a side first
    #     if np.random.rand() < 0.5:
    #         bread_xlim = [-0.28, -0.2]  # Left side
    #     else:
    #         bread_xlim = [0.2, 0.28]    # Right side
            
    #     # 1.1 Get Safe Position
    #     # Bread is small, approx 0.15x0.15 buffer
    #     bread_x, bread_y = sample_safe_xy(
    #         prohibited_areas=self.prohibited_area,
    #         xlim=bread_xlim,
    #         ylim=[-0.2, 0.05],
    #         size_xy=[0.15, 0.15]
    #     )

    #     # 1.2 Calculate Rotation (Replicating rand_pose logic manually)
    #     # Base qpos: [0.707, 0.707, 0.0, 0.0]
    #     # Random Z-rot: [-pi/4, pi/4] (centering the 0 to pi/4 range usually implies +/-)
    #     # Assuming original code meant 0 to pi/4 random offset:
    #     z_rot = np.random.uniform(-np.pi / 8, np.pi / 8) # Adjust range as needed
    #     base_quat = [0.707, 0.707, 0.0, 0.0]
    #     # Compose rotation (simplified for z-axis rotation)
        
    #     base_mat = t3d.quaternions.quat2mat(base_quat)
    #     rot_mat = t3d.euler.euler2mat(0, 0, z_rot)
    #     final_quat = t3d.quaternions.mat2quat(base_mat @ rot_mat)
        
    #     bread_pose = sapien.Pose([bread_x, bread_y, self.table_height_bias + 0.05], final_quat) # z is approximate

    #     # 1.3 Create Actor
    #     self.bread = create_actor(
    #         self,
    #         pose=bread_pose,
    #         modelname="075_bread",
    #         model_id=self.bread_id,
    #         convex=True,
    #     )
    #     self.bread.set_mass(0.001)

    #     # 1.4 Register Geometric Constraint
    #     # Crucial for V-CAGE: Update map so Skillet doesn't spawn inside Bread
    #     self.add_prohibit_area(self.bread, padding=0.03)

    #     # ==============================================================================
    #     # 2. Place Skillet (Context-Aware)
    #     # ==============================================================================
    #     self.model_id_list = [0, 1, 2, 3]
    #     self.skillet_id = np.random.choice(self.model_id_list)

    #     # Constraint: Skillet goes on opposite side of Bread
    #     if bread_x < 0:
    #         skillet_xlim = [0.15, 0.25]
    #     else:
    #         skillet_xlim = [-0.25, -0.15]

    #     # 2.1 Get Safe Position (Checking against Bread's prohibited area)
    #     # Skillet is larger, approx 0.25x0.25 buffer
    #     sk_x, sk_y = sample_safe_xy(
    #         prohibited_areas=self.prohibited_area,
    #         xlim=skillet_xlim,
    #         ylim=[-0.2, 0.05],
    #         size_xy=[0.25, 0.25] 
    #     )

    #     # 2.2 Calculate Rotation
    #     # Base qpos: [0, 0, 0.707, 0.707]
    #     z_rot_sk = np.random.uniform(-np.pi / 12, np.pi / 12) # +/- pi/12 is roughly pi/6 range
    #     base_quat_sk = [0, 0, 0.707, 0.707]
    #     base_mat_sk = t3d.quaternions.quat2mat(base_quat_sk)
    #     rot_mat_sk = t3d.euler.euler2mat(0, 0, z_rot_sk)
    #     final_quat_sk = t3d.quaternions.mat2quat(base_mat_sk @ rot_mat_sk)

    #     skillet_pose = sapien.Pose([sk_x, sk_y, self.table_height_bias + 0.05], final_quat_sk)

    #     # 2.3 Create Actor
    #     self.skillet = create_actor(
    #         self,
    #         pose=skillet_pose,
    #         modelname="106_skillet",
    #         model_id=self.skillet_id,
    #         convex=True,
    #     )
    #     self.skillet.set_mass(0.01)

    #     # 2.4 Register Geometric Constraint
    #     self.add_prohibit_area(self.skillet, padding=0.05)



    def load_actors(self):
        # ==============================================================================
        # 1. Place Bread (Context-Aware)
        # ==============================================================================
        id_list = [0, 1, 3, 5, 6]
        self.bread_id = np.random.choice(id_list)

        # 1.1 Pick Side
        if np.random.rand() < 0.5:
            bread_xlim = [-0.28, -0.2]  # Left
        else:
            bread_xlim = [0.2, 0.28]    # Right

        # 1.2 Get Safe Position (Use get_random_safe_pose!)
        # Note: We pass 'self' because 'self' is the 'env' instance
        bread_pose = get_random_safe_pose(
            self, 
            xlim=bread_xlim,
            ylim=[-0.2, 0.05],
            qpos=[0.707, 0.707, 0.0, 0.0],
            rotate_rand=True,
            rotate_lim=[0, np.pi/4, 0], # Z-rotation range
            padding=0.05
        )

        # 1.3 Create Actor
        self.bread = create_actor(
            self,
            pose=bread_pose,
            modelname="075_bread",
            model_id=self.bread_id,
            convex=True,
        )
        self.bread.set_mass(0.001)

        # 1.4 Register Bread as Obstacle
        # (Check if add_prohibit_area is a method of 'self' - the environment)
        self.add_prohibit_area(self.bread, padding=0.03)

        # ==============================================================================
        # 2. Place Skillet
        # ==============================================================================
        self.model_id_list = [0, 1, 2, 3]
        self.skillet_id = np.random.choice(self.model_id_list)

        # Constraint: Skillet goes on opposite side
        # bread_pose.p[0] gets the x-coordinate of the SAFE pose we just found
        if bread_pose.p[0] < 0:
            skillet_xlim = [0.15, 0.25]
        else:
            skillet_xlim = [-0.25, -0.15]

        # 2.1 Get Safe Position
        skillet_pose = get_random_safe_pose(
            self,
            xlim=skillet_xlim,
            ylim=[-0.2, 0.05],
            qpos=[0, 0, 0.707, 0.707],
            rotate_rand=True,
            rotate_lim=[0, np.pi/6, 0],
            padding=0.15 # Larger padding for skillet
        )

        # 2.2 Create Actor
        self.skillet = create_actor(
            self,
            pose=skillet_pose,
            modelname="106_skillet",
            model_id=self.skillet_id,
            convex=True,
        )
        self.skillet.set_mass(0.01)

        # 2.3 Register Skillet
        self.add_prohibit_area(self.skillet, padding=0.05)



    def play_once(self):
        self.together_open_gripper(save_freq=None)
        
        # Determine which arm to use based on skillet position (right if on positive x, left otherwise)
        arm_tag = ArmTag("right" if self.skillet.get_pose().p[0] > 0 else "left")

        # Grasp the skillet and bread simultaneously with dual arms
        self.move(
            self.grasp_actor(self.skillet, arm_tag=arm_tag, pre_grasp_dis=0.07, gripper_pos=0),
            self.grasp_actor(self.bread, arm_tag=arm_tag.opposite, pre_grasp_dis=0.07, gripper_pos=0),
        )

        # Lift both arms
        self.move(
            self.move_by_displacement(arm_tag=arm_tag, z=0.1, move_axis="arm"),
            self.move_by_displacement(arm_tag=arm_tag.opposite, z=0.1),
        )

        # Define a custom target pose for the skillet based on its side (left or right)
        target_pose = self.get_arm_pose(arm_tag=arm_tag)
        if arm_tag == "left":
            # Set specific position and orientation for left arm
            target_pose[:2] = [-0.1, -0.05]
            target_pose[2] -= 0.05
            target_pose[3:] = [-0.707, 0, -0.707, 0]
        else:
            # Set specific position and orientation for right arm
            target_pose[:2] = [0.1, -0.05]
            target_pose[2] -= 0.05
            target_pose[3:] = [0, 0.707, 0, -0.707]

        # Place the skillet to the defined target pose
        self.move(self.move_to_pose(arm_tag=arm_tag, target_pose=target_pose))

        # Get the functional point of the skillet as placement target for the bread
        target_pose = self.skillet.get_functional_point(0)

        # Place the bread onto the skillet
        self.move(
            self.place_actor(
                self.bread,
                target_pose=target_pose,
                arm_tag=arm_tag.opposite,
                constrain="free",
                pre_dis=0.05,
                dis=0.05,
            ))

        self.info["info"] = {
            "{A}": f"106_skillet/base{self.skillet_id}",
            "{B}": f"075_bread/base{self.bread_id}",
            "{a}": str(arm_tag),
        }
        return self.info

    def check_success(self):
        target_pose = self.skillet.get_functional_point(0)
        bread_pose = self.bread.get_pose().p
        return (np.all(abs(target_pose[:2] - bread_pose[:2]) < [0.035, 0.035])
                and target_pose[2] > 0.76 + self.table_z_bias and bread_pose[2] > 0.76 + self.table_z_bias)
