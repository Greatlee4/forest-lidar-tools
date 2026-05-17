import numpy as np
import laspy

def random_downsample(points, keep_ratio=0.5):
    """
    随机下采样点云，保留 keep_ratio 比例的点。
    points: (N, 3) 的 NumPy 数组
    keep_ratio: 保留比例，例如 0.5 表示保留一半
    返回: 下采样后的数组
    """
    if keep_ratio <= 0 or keep_ratio > 1:
        raise ValueError("keep_ratio 应在 (0, 1] 之间")
    n = points.shape[0]
    keep_n = int(n * keep_ratio)
    indices = np.random.choice(n, size=keep_n, replace=False)
    return points[indices, :]

def z_filter(points, z_min, z_max):
    """
    根据 Z 值范围滤波，去除极高或极低的噪声点。
    points: (N, 3) 数组
    z_min, z_max: Z 轴保留区间
    返回: 滤波后的数组，以及布尔掩码
    """
    mask = (points[:, 2] >= z_min) & (points[:, 2] <= z_max)
    return points[mask, :], mask

# ----- 实际处理流程 -----
# 1. 读取原始点云
las = laspy.read("data/classified.las")  # 或用 sample.las，这里用分类的
points = np.vstack((las.x, las.y, las.z)).transpose()
print(f"原始点数: {points.shape[0]}")
print(f"原始 Z 范围: [{points[:,2].min():.2f}, {points[:,2].max():.2f}]")

# 2. 滤波：去除 Z < 0 或 Z > 30 的明显异常值
filtered_points, _ = z_filter(points, 0.0, 30.0)
print(f"滤波后点数: {filtered_points.shape[0]}")

# 3. 下采样：保留 30% 的点
sampled_points = random_downsample(filtered_points, keep_ratio=0.3)
print(f"下采样后点数 (30%): {sampled_points.shape[0]}")

# 4.（可选）将处理后的点云保存为新的 LAS 文件
# 创建新 LAS 并写入
header = laspy.LasHeader(version="1.2", point_format=3)
header.offsets = [sampled_points[:,0].min(), sampled_points[:,1].min(), sampled_points[:,2].min()]
header.scales = [0.001, 0.001, 0.001]
out_las = laspy.LasData(header)
out_las.x = sampled_points[:, 0]
out_las.y = sampled_points[:, 1]
out_las.z = sampled_points[:, 2]
# 可复制原始分类（如果需要）
if len(las.classification) == len(points):  # 保证分类数组长度匹配
    # 注意我们筛选了，需要保留对应的分类
    # 为简单起见，这里统一设为0
    out_las.classification = np.zeros(len(sampled_points), dtype=np.uint8)
out_las.write("data/downsampled.las")
print("已保存 data/downsampled.las")