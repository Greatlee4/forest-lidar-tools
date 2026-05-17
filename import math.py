import math

radius = 20.0  # 树冠半径（米）
area = math.pi * radius ** 2
print(f"半径 {radius} 米的树冠投影面积：{area:.2f} 平方米")

# 直接使用 sqrt 计算树高（粗略公式 h = dbh^0.8）
dbh = 25
height = math.sqrt(dbh) * 2.5
print(f"胸径 {dbh} cm 估算树高：{height:.2f} m")

import random

def generate_tree_points(n=10, x_range=(0, 100), y_range=(0, 100)):
    """在指定矩形样地内随机生成 n 棵树的位置（x, y）"""
    points = []
    for _ in range(n):
        x = random.uniform(*x_range)   # *解包元组，等价于 random.uniform(0,100)
        y = random.uniform(*y_range)
        points.append((round(x, 2), round(y, 2)))
    return points

# 生成 12 棵树的坐标
trees = generate_tree_points(12, (0, 100), (0, 80))
print("生成的随机树木坐标：")
for i, (x, y) in enumerate(trees, start=1):
    print(f"  树{i:02d}: ({x:6.2f}, {y:6.2f})")

# 扩展：给每棵树加随机胸径
def generate_tree_data(n=10):
    data = []
    for _ in range(n):
        x = random.uniform(0, 100)
        y = random.uniform(0, 100)
        dbh = round(random.uniform(8.0, 45.0), 1)
        data.append((x, y, dbh))
    return data

print("\n随机树木数据（坐标 + 胸径）：")
for i, (x, y, dbh) in enumerate(generate_tree_data(8), start=1):
    print(f"  树{i}: 坐标({x:6.2f}, {y:6.2f})  胸径 {dbh:5.1f} cm")