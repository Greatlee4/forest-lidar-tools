import numpy as np

# 模拟点云数据：10个点，每点 (x, y, z)
np.random.seed(42)  # 固定随机种子，让结果可复现
points = np.random.uniform(0, 100, (10, 3))   # 形状 (10,3)
print("原始点云:\n", points)
print("形状:", points.shape)   # (10, 3)

# ---- 1. 基础切片 ----
# 取前3个点
first_three = points[:3, :]   # 前3行，所有列
print("前3个点:\n", first_three)

# 取所有点的 X 坐标（第一列）
x_coords = points[:, 0]
print("X 坐标:", x_coords)

# 取第 3 到第 6 个点的 Y 和 Z 列
subset = points[2:6, 1:3]     # 行索引2到5，列索引1和2
print("部分 Y,Z:\n", subset)

# 取最后两个点的所有列
last_two = points[-2:, :]
print("最后两个点:\n", last_two)

# ---- 2. 布尔索引 ----
# 目标：筛选 Z 坐标 > 50 的点（假设 Z 高程 > 50 为高层植被点）

# 创建条件数组（布尔数组）
condition = points[:, 2] > 50   # 第2列（Z）> 50
print("布尔条件:", condition)

# 使用条件数组直接索引
high_z_points = points[condition]
print("Z > 50 的点:\n", high_z_points)

# 筛选：Z > 50 且 X < 50 的点
complex_cond = (points[:, 2] > 50) & (points[:, 0] < 50)
selected = points[complex_cond]
print("Z>50 且 X<50 的点:\n", selected)

# 筛选：Z < 20 或 Y > 80 的点
selected2 = points[(points[:, 2] < 20) | (points[:, 1] > 80)]
print("Z<20 或 Y>80 的点:\n", selected2)

# 非操作：Z 不大于 50 的点（即 <=50）
selected3 = points[~(points[:, 2] > 50)]
print("Z <= 50 的点:\n", selected3)

# 把 Z > 50 的点的 Z 坐标改为 50（相当于截断）
points_copy = points.copy()
points_copy[points_copy[:, 2] > 50, 2] = 50
print("截断后的点云:\n", points_copy)