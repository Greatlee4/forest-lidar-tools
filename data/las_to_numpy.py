import numpy as np
import laspy

las_file_path = "data/sample.las"

try:
    # 使用 laspy.read 一次性读取全部数据
    las = laspy.read(las_file_path)

    # 提取 X, Y, Z 坐标并叠成 (N, 3) 数组
    points = np.vstack((las.x, las.y, las.z)).transpose()
    
    print("========== 点云坐标范围 ==========")
    print(f"总点数: {points.shape[0]}")
    print(f"X 范围: [{np.min(points[:, 0]):.3f}, {np.max(points[:, 0]):.3f}]")
    print(f"Y 范围: [{np.min(points[:, 1]):.3f}, {np.max(points[:, 1]):.3f}]")
    print(f"Z 范围: [{np.min(points[:, 2]):.3f}, {np.max(points[:, 2]):.3f}]")
    
except FileNotFoundError:
    print(f"错误：文件 {las_file_path} 不存在。")
