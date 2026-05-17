# 测试个人库
import sys
sys.path.append(r'C:\Users\lenovo\Desktop\Python\mylib')  # 如果不在同一目录

from forest_utils import calc_volume
from tree_oop import Tree
from numpy_helpers import generate_random_cloud, point_stats

# 测试函数
print("单木材积:", calc_volume(25, 15))

# 测试类
t = Tree(30, 18, "Pine")
print(t.describe())

# 测试 NumPy 点云
cloud = generate_random_cloud(50)
print(point_stats(cloud))