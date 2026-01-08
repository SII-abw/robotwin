import matplotlib.pyplot as plt
import numpy as np

def draw_scene_schematic():
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')

    # 1. 画桌面 (Table)
    # 假设桌子大小 1.2m x 0.6m
    x = np.linspace(-0.6, 0.6, 2)
    y = np.linspace(-0.3, 0.3, 2)
    X, Y = np.meshgrid(x, y)
    Z = np.zeros_like(X) # 桌面高度设为 Z=0 (相对坐标)
    ax.plot_surface(X, Y, Z, alpha=0.2, color='gray')
    ax.text(0, 0.35, 0, "Table Edge", ha='center')

    # 2. 画坐标系 (Coordinate System)
    # 原点 (0,0,0)
    origin = [0, 0, 0]
    length = 0.15
    # X轴 (红): 左右
    ax.quiver(0, 0, 0, length, 0, 0, color='r', arrow_length_ratio=0.2, linewidth=2)
    ax.text(length, 0, 0, "+X (Right)", color='r')
    ax.text(-length, 0, 0, "-X (Left)", color='r')
    
    # Y轴 (绿): 前后
    ax.quiver(0, 0, 0, 0, length, 0, color='g', arrow_length_ratio=0.2, linewidth=2)
    ax.text(0, length, 0, "+Y (Back)", color='g')
    
    # Z轴 (蓝): 上下
    ax.quiver(0, 0, 0, 0, 0, length, color='b', arrow_length_ratio=0.2, linewidth=2)
    ax.text(0, 0, length, "+Z (Up)", color='b')

    # 3. 标注物体位置 (根据代码逻辑)
    # Left Arm (大致位置示意)
    ax.scatter([-0.4], [0], [0.2], c='black', s=200, marker='^', label='Left Arm Base')
    
    # Object (扑克牌/车): xlim=[-0.25, -0.2]
    obj_x, obj_y, obj_z = -0.225, 0, 0.02
    ax.scatter([obj_x], [obj_y], [obj_z], c='orange', s=100, marker='s', label='Object (Card/Car)')
    # 标注 Object 坐标
    ax.text(obj_x, obj_y, obj_z+0.05, f"Object\n({obj_x}, {obj_y})", ha='center')

    # Basket (篮子): xlim=[0.02, 0.02]
    bask_x, bask_y, bask_z = 0.02, -0.065, 0.05
    ax.scatter([bask_x], [bask_y], [bask_z], c='blue', s=300, marker='o', alpha=0.5, label='Basket')
    ax.text(bask_x, bask_y, bask_z+0.05, f"Basket\n({bask_x}, {bask_y})", ha='center')

    # 设置图形属性
    ax.set_xlabel('X Axis (Left/Right)')
    ax.set_ylabel('Y Axis (Front/Back)')
    ax.set_zlabel('Z Axis (Height)')
    ax.set_title('RoboTwin Task: Place Object in Basket (Left Arm Setup)')
    ax.set_xlim([-0.5, 0.5])
    ax.set_ylim([-0.4, 0.4])
    ax.set_zlim([0, 0.5])
    ax.legend()
    
    # 设置视角 (俯视偏侧面)
    ax.view_init(elev=30, azim=-60)
    
    print("Coordinates Visualization Generated.")
    plt.savefig('utils/test/coord_sys.png')
    # plt.show()

if __name__ == "__main__":
    draw_scene_schematic()