from ._base_task import Base_Task
from .utils import *
import sapien
import math, sys, os

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from utils.scene_utils import get_random_safe_pose


class open_laptop(Base_Task):

    def setup_demo(self, is_test=False, **kwags):
        super()._init_task_env_(**kwags)

    def load_actors(self):
        # ==============================================================================
        # 1. Place Laptop (Context-Aware)
        # ==============================================================================
        self.model_name = "015_laptop"
        self.model_id = np.random.randint(0, 11)

        # Original Constraints: Center area ([-0.05, 0.05]), close to user ([-0.1, 0.05])
        # We need to be careful here because this is a prime spot for collisions.
        # get_random_safe_pose will verify if this spot is actually open.
        laptop_pose = get_random_safe_pose(
            self,
            xlim=[-0.05, 0.05],
            ylim=[-0.1, 0.05],
            qpos=[0.7, 0, 0, 0.7],  # Original orientation
            rotate_rand=True,
            rotate_lim=[0, 0, np.pi / 3],
            padding=0.15            # Laptop is wide/flat, needs generous padding
        )

        # Create Articulated Object (Laptop needs create_urdf_object usually, not create_actor)
        # Assuming you have a wrapper or need to call standard sapien loader:
        loader = self.scene.create_urdf_loader()
        loader.fix_root_link = True
        
        # Note: If you have a specific wrapper 'create_urdf_actor' in your utils, use that.
        # Below is the standard way to load it at the safe pose we found.
        # model_path = f"assets/{self.model_name}/{self.model_id}/mobility.urdf" # Adjust path logic as per your repo
        # Or if you have a helper function 'create_sapien_urdf_obj' that takes a pose:
        
        # Since I don't see your specific 'create_urdf' helper implementation, 
        # I will use a generic structure compatible with the 'pose' argument.
        # You likely have a function similar to create_actor but for URDFs.
        
        # 'rand_create_sapien_urdf_obj' 
        
        loader = self.scene.create_urdf_loader()
        loader.fix_root_link = True
        filename = f"assets/{self.model_name}/{self.model_id}/mobility.urdf" # Check your asset path
        self.laptop = loader.load(filename)
        self.laptop.set_root_pose(laptop_pose)

        # 2. Set Joint State (Open the laptop slightly)
        limit = self.laptop.get_qlimits()[0]
        # Open to 20% of its range
        self.laptop.set_qpos([limit[0] + (limit[1] - limit[0]) * 0.2])
        
        # 3. Physics Properties
        for link in self.laptop.get_links():
             link.set_mass(0.01) # Set mass for links
        
        # Register Laptop as Obstacle
        self.add_prohibit_area(self.laptop, padding=0.1)

    def play_once(self):
        # 0 通常接近闭合，1 (或 0.08m) 通常是张开，取决于你的 robot 定义
        self.together_open_gripper(save_freq=None)

        face_prod = get_face_prod(self.laptop.get_pose().q, [1, 0, 0], [1, 0, 0])
        arm_tag = ArmTag("left" if face_prod > 0 else "right")
        self.arm_tag = arm_tag

        # Grasp the laptop
        self.move(self.grasp_actor(self.laptop, arm_tag=arm_tag, pre_grasp_dis=0.08, contact_point_id=0))

        for _ in range(15):
            # Get target rotation pose
            self.move(
                self.grasp_actor(
                    self.laptop,
                    arm_tag=arm_tag,
                    pre_grasp_dis=0.0,
                    grasp_dis=0.0,
                    contact_point_id=1,
                ))
            if not self.plan_success:
                break
            if self.check_success(target=0.5):
                break

        self.info["info"] = {
            "{A}": f"{self.model_name}/base{self.model_id}",
            "{a}": str(arm_tag),
        }
        return self.info

    def check_success(self, target=0.4):
        limit = self.laptop.get_qlimits()[0]
        qpos = self.laptop.get_qpos()
        rotate_pose = self.laptop.get_contact_point(1)
        tip_pose = (self.robot.get_left_endpose() if self.arm_tag == "left" else self.robot.get_right_endpose())
        dis = np.sqrt(np.sum((np.array(tip_pose[:3]) - np.array(rotate_pose[:3]))**2))
        return qpos[0] >= limit[0] + (limit[1] - limit[0]) * target and dis < 0.1
