import numpy as np

# 1. 生成模拟点云 (100个点，X,Y范围0-100, Z范围0-20 模拟树高或高程)
np.random.seed(123)
points = np.column_stack([
    np.random.uniform(0, 100, 100),   # X
    np.random.uniform(0, 100, 100),   # Y
    np.random.uniform(0, 20, 100)     # Z (高程/树高)
])
print("点云形状:", points.shape)

# 2. 查看基本信息
print("\n前5个点:\n", points[:5, :])
print("X 坐标范围: [{:.1f}, {:.1f}]".format(points[:, 0].min(), points[:, 0].max()))
print("Z 平均高程: {:.2f}".format(points[:, 2].mean()))

# 3. 布尔索引练习
# a) 筛选 Z > 10 的点（假设为高层植被）
high_canopy = points[points[:, 2] > 10]
print(f"\nZ>10 的点数: {high_canopy.shape[0]}")

# b) 筛选 40 < X < 60 且 Y > 50 且 Z > 5 的点
mask = (points[:, 0] > 40) & (points[:, 0] < 60) & \
       (points[:, 1] > 50) & (points[:, 2] > 5)
sample_region = points[mask]
print(f"特定区域点 (40<X<60, Y>50, Z>5): {sample_region.shape[0]} 个")
if sample_region.size > 0:
    print("样本点:\n", sample_region)

# 4. 修改：将 Z < 2 的点的 Z 设为 0（地面点）
points[points[:, 2] < 2, 2] = 0
print("\n处理后的 Z 最小值:", points[:, 2].min())