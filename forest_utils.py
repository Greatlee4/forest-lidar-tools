"""
forest_utils.py — 林业与点云处理工具集
包含 LAS 处理、空间滤波、统计、可视化辅助功能
"""

import numpy as np
import laspy
import math
import os

# ======================= LAS 输入输出 =======================
def read_las(filepath):
    """读取 LAS 文件，返回 laspy LasData 对象"""
    return laspy.read(filepath)

def las_to_xyz_numpy(las):
    """从 LasData 提取 x,y,z 坐标，返回 (N,3) 的 NumPy 数组"""
    return np.vstack((las.x, las.y, las.z)).transpose()

def export_xyz_to_txt(points, txt_path, delimiter=' ', header=None):
    """
    将 (N,3) 或 (N,4) 的点数组导出为 ASCII 文件。
    points: NumPy 数组
    """
    if points.ndim == 1:
        points = points.reshape(-1, 3)
    fmt = ['%.3f'] * points.shape[1]
    np.savetxt(txt_path, points, delimiter=delimiter, header=header, comments='', fmt=fmt)

def export_las_to_txt(las_path, txt_path, delimiter=' ', include_class=False):
    """LAS -> TXT，保留固定小数，可包含分类"""
    las = read_las(las_path)
    pts = las_to_xyz_numpy(las)
    if include_class and hasattr(las, 'classification'):
        cls = las.classification.reshape(-1,1)
        pts = np.hstack((pts, cls))
    export_xyz_to_txt(pts, txt_path, delimiter)

# ======================= 点云滤波与裁剪 =======================
def crop_point_cloud(points, x_range=None, y_range=None, z_range=None):
    """
    对 (N,3) 点云进行立方体裁剪，返回掩码和裁剪后数组。
    范围参数为 (min, max) 元组，None 表示不限制该轴。
    """
    mask = np.ones(points.shape[0], dtype=bool)
    if x_range:
        mask &= (points[:,0] >= x_range[0]) & (points[:,0] <= x_range[1])
    if y_range:
        mask &= (points[:,1] >= y_range[0]) & (points[:,1] <= y_range[1])
    if z_range:
        mask &= (points[:,2] >= z_range[0]) & (points[:,2] <= z_range[1])
    return points[mask], mask

def crop_las_file(input_path, output_path, x_range, y_range, z_range):
    """对 LAS 文件进行立方体裁剪并保存"""
    las = read_las(input_path)
    pts = las_to_xyz_numpy(las)
    cropped_pts, mask = crop_point_cloud(pts, x_range, y_range, z_range)
    if cropped_pts.size == 0:
        print("裁剪后无点，未保存")
        return None
    # 创建新的 LasData（简单起见，仅复制坐标，其他属性可扩展）
    out_las = laspy.LasData(laspy.LasHeader(version=las.header.version,
                                            point_format=las.header.point_format.id))
    out_las.x = cropped_pts[:,0]
    out_las.y = cropped_pts[:,1]
    out_las.z = cropped_pts[:,2]
    # 尽可能保留分类等维度
    for dim in las.point_format.dimension_names:
        if dim in ['X', 'Y', 'Z']:
            continue
        if hasattr(las, dim):
            arr = getattr(las, dim)
            if arr.size == las.header.point_count:
                setattr(out_las, dim, arr[mask])
    out_las.write(output_path)
    print(f"裁剪完成：{len(cropped_pts)} 点 -> {output_path}")
    return out_las

def random_downsample(points, keep_ratio=0.5):
    """随机下采样，保留一定比例的点"""
    n = points.shape[0]
    keep_n = max(1, int(n * keep_ratio))
    indices = np.random.choice(n, size=keep_n, replace=False)
    return points[indices]

def z_filter(points, z_min=-np.inf, z_max=np.inf):
    """基于 Z 坐标的简单滤波"""
    mask = (points[:,2] >= z_min) & (points[:,2] <= z_max)
    return points[mask], mask

# ======================= 统计函数 =======================
def point_cloud_stats(points):
    """返回点云基本统计字典（X,Y,Z 范围、均值、标准差）"""
    if points.size == 0:
        return {}
    return {
        'count': points.shape[0],
        'x_min': points[:,0].min(), 'x_max': points[:,0].max(),
        'y_min': points[:,1].min(), 'y_max': points[:,1].max(),
        'z_min': points[:,2].min(), 'z_max': points[:,2].max(),
        'z_mean': points[:,2].mean(), 'z_std': points[:,2].std()
    }

def classify_dbh(dbh_list, thresholds=(15, 30)):
    """
    胸径分级统计：返回[小树, 中树, 大树]数量。
    thresholds: (中树下限, 大树下限)
    """
    small = sum(1 for d in dbh_list if d < thresholds[0])
    medium = sum(1 for d in dbh_list if thresholds[0] <= d < thresholds[1])
    big = sum(1 for d in dbh_list if d >= thresholds[1])
    return small, medium, big

def calc_volume(dbh, height, form_factor=0.5):
    """单木材积估计（立方米）"""
    r_m = dbh / 200.0
    basal_area = math.pi * r_m ** 2
    return form_factor * basal_area * height

# ======================= 批量处理 =======================
def batch_count_points(folder, ext='.las'):
    """批量统计文件夹内 LAS 文件点数，返回总点数和文件统计字典"""
    stats = {}
    total = 0
    for fname in os.listdir(folder):
        if fname.lower().endswith(ext):
            fpath = os.path.join(folder, fname)
            with laspy.open(fpath) as f:
                cnt = f.header.point_count
                stats[fname] = cnt
                total += cnt
    return total, stats

# ======================= 可视化辅助 =======================
def plot_xy_projection(points, color_by_z=True, ax=None, title="点云 XY 投影"):
    """快速绘制 XY 投影散点图"""
    import matplotlib.pyplot as plt
    if ax is None:
        fig, ax = plt.subplots()
    if color_by_z and points.shape[1] >= 3:
        sc = ax.scatter(points[:,0], points[:,1], c=points[:,2], s=1, cmap='viridis')
        plt.colorbar(sc, ax=ax, label='Z')
    else:
        ax.scatter(points[:,0], points[:,1], s=1)
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_title(title)
    ax.axis('equal')
    return ax