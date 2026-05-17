import numpy as np
import laspy
import os

os.makedirs("data/batch", exist_ok=True)

for i in range(3):
    n_points = np.random.randint(500, 1500)
    x = np.random.uniform(0, 100, n_points)
    y = np.random.uniform(0, 100, n_points)
    z = np.random.uniform(0, 20, n_points)
    
    header = laspy.LasHeader(version="1.2", point_format=3)
    header.offsets = [x.min(), y.min(), z.min()]
    header.scales = [0.001, 0.001, 0.001]
    las = laspy.LasData(header)
    las.x, las.y, las.z = x, y, z
    las.classification = np.zeros(n_points, dtype=np.uint8)
    
    filename = f"data/batch/plot_{i+1}.las"
    las.write(filename)
    print(f"生成 {filename}，点数 {n_points}")

print("批量测试文件生成完毕。")