import numpy as np
import laspy

# 生成一个样地：多数为植被，少量地面和建筑
np.random.seed(20250511)
n = 2000
x = np.random.uniform(0, 100, n)
y = np.random.uniform(0, 100, n)
z = np.random.uniform(0, 20, n)

# 随机分配分类码
# 2: 地面 (z 较低的 15% 点)，3,4,5: 不同高度的植被点，6: 少量建筑
classification = np.full(n, 0, dtype=np.uint8)
# 地面：z < 0.5
ground_mask = z < 0.5
classification[ground_mask] = 2

# 植被：按 z 范围分类
low_veg_mask = (z >= 0.5) & (z < 3)
mid_veg_mask = (z >= 3) & (z < 8)
high_veg_mask = (z >= 8)
classification[low_veg_mask] = 3
classification[mid_veg_mask] = 4
classification[high_veg_mask] = 5

# 少量建筑：随机选取一些点，分类为6，抬高Z
building_indices = np.random.choice(n, size=50, replace=False)
classification[building_indices] = 6
z[building_indices] += np.random.uniform(2, 5, 50)

# 创建 LasData
header = laspy.LasHeader(version="1.2", point_format=3)
header.offsets = [x.min(), y.min(), z.min()]
header.scales = [0.001, 0.001, 0.001]
las = laspy.LasData(header)
las.x, las.y, las.z = x, y, z
las.classification = classification

las.write("data/classified.las")
print("已生成 data/classified.las，包含分类码。")