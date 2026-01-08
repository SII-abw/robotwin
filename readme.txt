bash collect_data.sh place_mouse_pad demo_randomized 0
用envs_gen的代码生成视频










nohup python run_sft_all_tasks.py > ./logs/run_sft_all_tasks_1118.log 2>&1 &
nohup python run_all_tasks_shell1.py > ./logs/run_all_tasks/run_all_tasks_shell1_1122_1.log 2>&1 &
nohup python run_all_tasks_shell2.py > ./logs/run_all_tasks/run_all_tasks_shell2_1122_1.log 2>&1 &
nohup python run_all_tasks_shell3.py > ./logs/run_all_tasks/run_all_tasks_shell3_1122_1.log 2>&1 &
nohup python run_all_tasks_shell4.py > ./logs/run_all_tasks/run_all_tasks_shell4_1122_1.log 2>&1 &
nohup python run_sft_all_tasks.py > ./logs/run_sft_all_tasks_0102.log 2>&1 &
1114375

export CUDA_VISIBLE_DEVICES=0

nohup python code_gen/sft_data.py place_object_stand > logs/place_object_stand.log 2>&1 &

# genearate simulated data with deepseek/
python code_gen/task_generation_template.py place_object_stand 

# sys.exit() 

############ gemini3 ############
from google import genai
api key in utils/constants
if not gemini_api:
    print("Warning: GEMINI_API_KEY not found in environment variables.")
    return None
    
client = genai.Client(api_key=gemini_api)
response = client.models.generate_content(
    model="gemini-3-pro-preview",
    contents=[prompt, img],
)
response_text = response.text


############ sidenotes ############
rand_pose()
qpos: 基础朝向（比如瓶子默认是竖着的）
rotate_rand: 如果开启，会根据 rotate_lim（欧拉角限制）生成一个随机旋转 rotate_quat
核心算法: t3d.quaternions.qmult(rotate, rotate_quat)。它将基础朝向与随机扰动相乘，得到了最终的朝向。
这保证了物体既保持大体正确的姿态（如平放），又有一定的随机性。


envs/utils/rand_create_actor.py
rand_create_actor(
    scene=self,
    modelname=self.basket_name,
    model_id=self.basket_id,
    xlim=[0.02, 0.02],
    ylim=[-0.08, -0.05],
    # Quaternion Position 四元数 物体是“朝上”、“朝下”还是“斜着”放的。
    # 0.5 是一个特定的旋转角度，目的是让篮子或物体在生成时，初始姿态就是平放或者摆正的
    qpos=[0.5, 0.5, 0.5, 0.5], # 设置物体的初始旋转姿态。对象通常会有一定的随机旋转
    convex=True,
)

_take_picture() happen in take_dense_action()
play_once() 调用 self.move()调用 self.take_dense_action()
它是机器人的**“底层动作执行引擎, 一个核心函数
如果说 move_to_pose 是“导航员”（负责规划路线），那么 take_dense_action 就是“驾驶员”（负责踩油门、打方向盘，一步步把车开过去
核心功能：把“规划”变成“现实”
它的作用是接收一串预先计算好的**密集（Dense）**轨迹点，然后逐帧控制机器人去执行，同时驱动物理引擎和数据采集。
这里的“Dense（密集）”指的是：规划器生成的不是简单的“起点->终点”，而是包含了几十甚至上百个中间插值点的详细轨迹（包含位置、速度）。
它首先计算出最长的一条轨迹是多长 (max_control_len)，这决定了循环要跑多少次（也就是动作要持续多少个仿真步）。
for control_idx in range(max_control_len):
在每一个时间步 control_idx，它会查看当前这一帧，左臂、右臂、左爪、右爪分别应该在什么角度，并直接设置给机器人：
self.scene.step() 它告诉物理引擎, 计算下一毫秒世界会发生什么
数据保存 (self._take_picture() save as .pkl (Python Pickle)
它是一个字典 (Dictionary)RGB 图像数组, 深度图, 左右臂关节角度 (7维)，左爪开合度，endpose (末端姿态):机器手在空间中的 XYZ 坐标和旋转。
merge_pkl_to_hdf5_video()，把这些 .pkl 文件读取出来，合并成你看到的 .mp4 视频和 .hdf5 数据集文件（用于存储和组织大量数据的文件格式）。
RoboTwin 使用 TOPP (Time-Optimal Path Parameterization) 算法生成了非常平滑的密集轨迹，
take_dense_action 负责精准地回放这些轨迹，这样收集到的训练数据才是平滑、拟人且高质量的。

**“层级指挥系统”**
L1 最高指挥官 (play_once)：只发号施令：“把鼠标抓起来”，不知道具体的关节要转多少度，也不知道物理引擎怎么跑
L2 战术参谋 (self.move)：最关键的中转站，它接收 L1 的命令（目标坐标），然后调用运动规划算法（Planner，如 TOPP），
计算出一条平滑的轨迹（比如包含 50 个中间点的关节角度数组）。计算好轨迹后，它才会把这些数据打包成 control_seq，交给 L3。
L3 前线执行官 (self.take_dense_action)：它不思考，只执行。拿到 control_seq 后，它负责驱动物理引擎（scene.step()），并负责按快门拍照（保存数据）。


move() 的工作：
帮你解决了逆运动学（IK）和避障规划。你给它一个坐标 (0.5, 0.1, 0.2)，它帮你算出 7 个关节分别应该转多少度，
take_dense_action() 的要求：它要求你给它一个包含 50-100 帧数据的巨大数组，每一帧都包含 7 个关节的精确角度。

除了move(), together_open_gripper -> take_dense_action

RoboTwin 在干嘛
你在 code_gen/task_info.py 里写：
task_description, actor_list（有哪些物体, actor means object）
一个代码模板： class gpt_{task_name}({task_name}): def play_once(self): pass
然后脚本 task_generation_mm.py 调 LLM，
只生成 play_once() 的实现，保存到 envs_gen/gpt_${task_name}.py。





python code_gen/task_generation_general_template.py place_object_stand
res by deepseek
```python
class gpt_place_object_stand(place_object_stand):
    def play_once(self):
        tgt_object = self.object
        pre_grasp_dis = 0.1
        grasp_dis = 0
        move_by_displacement_z = 0.06
        target = self.displaystand
        target_func_point_id = 0
        place_pre_dis = 0.07
        place_dis = 0.02
        constrain_type = "free"

        # Determine which arm to use based on object's x position
        arm_tag = ArmTag("right" if tgt_object.get_pose().p[0] > 0 else "left")

        # Grasp the object with specified arm
        self.move(self.grasp_actor(tgt_object, arm_tag=arm_tag, pre_grasp_dis=pre_grasp_dis, grasp_dis=grasp_dis))
        # Lift the object up by 0.06 meters in z-direction
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=move_by_displacement_z))

        # Get the target pose from display stand's functional point
        displaystand_pose = target.get_functional_point(target_func_point_id)

        # Place the object onto the display stand with free constraint
        self.move(
            self.place_actor(
                tgt_object,
                arm_tag=arm_tag,
                target_pose=displaystand_pose,
                constrain=constrain_type,
                pre_dis=place_pre_dis,
                dis=place_dis,
            ))

        # Store information about the objects and arm used in the info dictionary
        self.info["info"] = {
            "{A}": f"{self.selected_modelname}/base{self.selected_model_id}",
            "{B}": f"074_displaystand/base{self.displaystand_id}",
            "{a}": str(arm_tag),
        }
        return self.info
```


# notes 2025-1026
# actor_list: all the actors (or entities/objects) involved in the current task
# e.g. "self.object" or "self.displaystand"展示台) represents a specific actor
# value is another dictionary containing its metadata — like name, description, and model name.
actor_list = {
    "self.displaystand": {
        "name": "展示台",
        "modelname": "074_displaystand"
    }
}
补充后变为：
{
    "self.displaystand": {
        "name": "展示台",
        "functional_points": [{"id": "fp1", "pos": [0, 0, 0]}],
        "contact_points": [{"id": "cp1", "pos": [0, 1, 0]}]
    }
}

deepseek generate_code:
enrich actor_list, 放进prompt 传给 deepseek

envs/_base_task.py
它基本上是所有具体任务的父类/骨架，把通用流程（场景搭建、复位、收集轨迹、记录、成功判定等）封装好，具体任务只需要继承它并实现若干钩子函数。

给deepseek的， 生成envs_gen/gpt_place_object_stand.py：
from envs._base_task import Base_Task
from envs.place_object_stand import place_object_stand
from envs.utils import *
import sapien

class gpt_place_object_stand(place_object_stand):
    def play_once(self):
        pass

envs/place_object_stand.py 是 “Place Object Stand（把物体放到展示台）” 这个任务的环境脚本。它会在两类流程里被用到：
数据采集
官方的数据合成器会“执行 envs 目录下的任务脚本”。当你用命令行指定 task_name=place_object_stand（例如 bash collect_data.sh place_object_stand demo_randomized 0）时，框架会动态加载 envs/place_object_stand.py，创建该任务环境并批量采集轨迹。
robotwin-platform.github.io

策略评测 / 部署
在“Deploy Your Policy”流程中，评测脚本会根据你选的任务名构建对应的环境，随后循环 obs -> policy -> action -> step 进行评测。
因此当任务是 “Place Object Stand” 时，就会用到 envs/place_object_stand.py 提供的环境定义。
当你在 RoboTwin 中选择/运行 “Place Object Stand” 任务进行数据采集或策略评测时，系统就会加载并使用 envs/place_object_stand.py。

        Prompt = (
            f"{BASIC_INFO}\n\n" 指令
            f"# Task description: \n{task_description}\n\n"
            f"# Actor List: \n{actor_list}\n\n"
            f"# Available API: \n{available_env_function}\n\n"
            f"# Function Example: \n{function_example}\n\n"
            f"# Code Template:\n{PICK_AND_PLACE_CODE_EXAMPLE}"
            f"# Current Json:\n{current_json}"
        )

function_example: You can directly use the actors provided in the actor_list:
target_pose etc

BASIC_INFO = '''
In this environment, distance 1 indicates 1 meter long. Pose is representated as 7 dimention, [x, y, z, qw, qx, qy, qz].
For a 7-dimensional Pose object, you can use Pose.p to get the [x, y, z] coordinates and Pose.q to get the [qw, qx, qy, qz] quaternion orientation.
All functions which has parameter actor, and all of actor should be in the Actor object.
In the world coordinate system, the positive directions of the xyz coordinate axes are right, front, and upper respectively, so the direction vectors on the right, front,
and upper sides are [1,0,0], [0,1,0], [0,0,1] respectively. In the same way, we can get the unit vectors of the left side, back side and down side.
Each actor in the environment has one or more functional points, which are specific locations designed for interactions. 
Access functional points using actor.get_functional_point(point_id, return_type), where return_type can be "pose", "p", or "q".

Please generate a JSON file based on the task information I provide: 
The keys in the JSON correspond to the variable names marked with PLACEHOLDERS in the code template, and you may refer to the current JSON; 
the values must be replaced with specific content (either fixed values or variables) 
suitable for the corresponding PLACEHOLDERS by combining the task information. 

Ensure that the final response contains only content in standard JSON format, with no extra characters whatsoever.

Please make sure target you selected in actor list
Please do not generate any thinking process or comments in the code, only provide the code directly.
'''

current_json
PICK_AND_PLACE_JSON={
    "tgt_object": None,
    "pre_grasp_dis":  None,
    "grasp_dis":  None,
    "contract_point_id_grasp":  None,
    "move_by_displacement_z":  None,
    "target":  None,
    "target_func_point_id":  None,
    "functional_point_id":  None,
    "place_pre_dis":  None,
    "place_dis":  None
}

PLACE_OBJECT_STAND = {
    "task_name": "place_object_stand",
    "task_description": "Use appropriate arm to place the object on the stand.\
                        Grasp the object with the specified arm. Place the object onto the display stand.\
                        Note: Set functional_point_id = None and pre_dis_axis='fp', because the object can be any object that is specified in the task.",
    "current_code": """
                class gpt_place_object_stand(place_object_stand):
                    def play_once(self):
                        PLACEHOLDER= None
                        #object to pick and place, you need change PLACEHOLDER to the actual object variable in the task
                        object= PLACEHOLDER
                        pre_grasp_dis=PLACEHOLDER
                        grasp_dis=PLACEHOLDER
                        contract_point_id_grasp=PLACEHOLDER
                        move_by_displacement_z=PLACEHOLDER
                        target=PLACEHOLDER
                        target_func_point_id=PLACEHOLDER
                        functional_point_id=PLACEHOLDER
                        place_pre_dis=PLACEHOLDER
                        place_dis=PLACEHOLDER

                        # don't change any code below this line,only need to change PLACEHOLDER above
                        
                        object_pose = object.get_pose().p
                        target_pose = target.get_functional_point(target_func_point_id)
                        # Select arm based on object's x position (right if positive, left if negative)
                        self.arm_tag = ArmTag("right" if object_pose[0] > 0 else "left")

                        # Grasp the object using selected arm with specific contact point
                        self.move(
                        # Lift the object up along z-axis
                        self.move(self.move_by_displacement(self.arm_tag, z=move_by_displacement_z, move_axis="arm"))

                        # Place the object onto the functional point
                        self.move(
                        # Move the arm up by 0.1m after placing
                        self.move(self.move_by_displacement(self.arm_tag, z=0.1, move_axis="arm"))
                """,
    "actor_list": {
        "self.object": {
            "name": "object",
            "description": "The object that needs to be placed on the stand.",
            "modelname": None,  # The object can be any object that is specified in the task
        },
        "self.displaystand": {
            "name": "displaystand",
            "description": "The display stand where the object needs to be placed.",
            "modelname": "074_displaystand",
        }
    }
}


PICK_AND_PLACE_CODE_EXAMPLE = """
    def play_once(self):
        PLACEHOLDER= None
        #object to pick and place, you need change PLACEHOLDER to the actual object variable in the task
        tgt_object=PLACEHOLDER
        pre_grasp_dis=PLACEHOLDER
        grasp_dis=PLACEHOLDER
        contract_point_id_grasp=PLACEHOLDER
        move_by_displacement_z=PLACEHOLDER
        target=PLACEHOLDER
        target_func_point_id=PLACEHOLDER
        functional_point_id=PLACEHOLDER
        place_pre_dis=PLACEHOLDER
        place_dis=PLACEHOLDER

        # don't change any code below this line,only need to change PLACEHOLDER above

res by deepseek
```json
{
    "tgt_object": "self.object",
    "pre_grasp_dis": 0.1,
    "grasp_dis": 0,
    "contract_point_id_grasp": null,
    "move_by_displacement_z": 0.07,
    "target": "self.displaystand",
    "target_func_point_id": 0,
    "functional_point_id": null,
    "place_pre_dis": 0.1,
    "place_dis": 0.02
}
```

res,json=generate_pick_and_place_code(res)
res
    def play_once(self):
        PLACEHOLDER= None
        #object to pick and place, you need change PLACEHOLDER to the actual object variable in the task
        tgt_object=self.object
        pre_grasp_dis=0.1
        grasp_dis=0
        contract_point_id_grasp=None
        move_by_displacement_z=0.07
        target=self.displaystand
        target_func_point_id=0
        functional_point_id=None
        place_pre_dis=0.1
        place_dis=0.02

        # don't change any code below this line,only need to change PLACEHOLDER above

        object_pose = tgt_object.get_pose().p
        target_pose = target.get_functional_point(target_func_point_id)
        # Select arm based on object's x position (right if positive, left if negative)
        self.arm_tag = ArmTag("right" if object_pose[0] > 0 else "left")

        # Grasp the object using selected arm with specific contact point
        self.move(
            self.grasp_actor(
                tgt_object,
                arm_tag=self.arm_tag,
                contact_point_id=contract_point_id_grasp,
                pre_grasp_dis=pre_grasp_dis,
                grasp_dis=grasp_dis,
            ))
        # Lift the object up along z-axis
        self.move(self.move_by_displacement(self.arm_tag, z=move_by_displacement_z, move_axis="arm"))

        # Place the object onto the functional point
        self.move(
            self.place_actor(
                tgt_object,
                target_pose=target_pose,
                arm_tag=self.arm_tag,
                pre_dis=place_pre_dis,
                dis=place_dis,
                functional_point_id=functional_point_id,
            ))
        # Move the arm up by 0.1m after placing
        self.move(self.move_by_displacement(self.arm_tag, z=0.1, move_axis="arm"))

when run(task) gpt-generated code, 
call test_gen_code.py def class_decorator_gen(task_name)to 
create class gpt_place_object_stand(place_object_stand)
place_object_stand is class from envs.place_object_stand, which has load_actors

上面是task_generation_template.py


下面是task_generation.py
function_example: 告诉LLM 怎么去用这些function
分类	作用
actor_list	任务里所有物体（锤子、展示台等）
ArmTag("left"/"right")	指定机械臂
get_functional_point()	获取物体上用于交互的关键点
grasp_actor()	抓取物体
place_actor()	放置物体
move_by_displacement()	沿某方向移动
open_gripper() / close_gripper()	控制夹爪开合
back_to_origin()	回原点
想象场景：
“用左臂抓起桌上的杯子 → 抬高一点 → 移动到展示台上方 → 放下 → 抬手 → 回到初始位置”
整套动作就可以完全用这套 API 表达。

with below, success rate is 90%
Example header you should inject at the start of play_once(self) (adapt names if needed):
    def play_once(self):
        tgt_object = self.object
        pre_grasp_dis = 0.1
        grasp_dis = 0
        contact_point_id_grasp = None
        move_by_displacement_z = 0.07
        target = self.displaystand
        target_func_point_id = 0
        functional_point_id = None
        place_pre_dis = 0.1
        place_dis = 0.02