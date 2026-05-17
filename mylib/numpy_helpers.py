# numpy_helpers.py
"""NumPy 数据处理辅助函数"""

import numpy as np

def generate_random_cloud(n=100, xlim=(0,100), ylim=(0,100), zlim=(0,25)):
    """生成随机点云数组 shape (n,3)"""
    x = np.random.uniform(*xlim, n)
    y = np.random.uniform(*ylim, n)
    z = np.random.uniform(*zlim, n)
    return np.column_stack((x, y, z))

def filter_by_z(points, z_min, z_max):
    """筛选 Z 值在区间内的点"""
    mask = (points[:, 2] >= z_min) & (points[:, 2] <= z_max)
    return points[mask]

def point_stats(points):
    """返回点云的统计字典"""
    return {
        'count': points.shape[0],
        'x_range': (points[:,0].min(), points[:,0].max()),
        'y_range': (points[:,1].min(), points[:,1].max()),
        'z_range': (points[:,2].min(), points[:,2].max()),
        'mean_z': points[:,2].mean(),
        'std_z': points[:,2].std()
    }