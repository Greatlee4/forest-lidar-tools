import numpy as np

# 固定随机种子，结果可复现
np.random.seed(20240506)

# 生成100个点的点云：X,Y 范围[0,100], Z 范围[0,25]（模拟树冠高程）
points = np.column_stack([
    np.random.uniform(0, 100, 100),   # X 坐标
    np.random.uniform(0, 100, 100),   # Y 坐标
    np.random.uniform(0, 25, 100)     # Z 坐标 (高程)
])
print("点云形状:", points.shape)   # (100, 3)

# 提取各列（便于使用）
x = points[:, 0]
y = points[:, 1]
z = points[:, 2]

# 计算统计量
print("\n========== 点云统计报告 ==========")
print(f"总点数: {points.shape[0]}")
print(f"X 范围: [{np.min(x):.2f}, {np.max(x):.2f}]")
print(f"Y 范围: [{np.min(y):.2f}, {np.max(y):.2f}]")
print(f"Z 范围: [{np.min(z):.2f}, {np.max(z):.2f}]")
print(f"X 平均值: {np.mean(x):.2f}, 标准差: {np.std(x):.2f}")
print(f"Y 平均值: {np.mean(y):.2f}, 标准差: {np.std(y):.2f}")
print(f"Z 平均值: {np.mean(z):.2f}, 标准差: {np.std(z):.2f}")
print(f"Z 中位数: {np.median(z):.2f}, 极差: {np.ptp(z):.2f}")

# 计算每一列的统计量（axis=0 是对每列操作）
col_mean = np.mean(points, axis=0)   # 三个平均值 (X_mean, Y_mean, Z_mean)
col_min = np.min(points, axis=0)
col_max = np.max(points, axis=0)

print("\n各列统计 (X, Y, Z):")
print(f"平均值: {col_mean}")
print(f"最小值: {col_min}")
print(f"最大值: {col_max}")