import numpy as np
import matplotlib.pyplot as plt

# ------ 1. 生成模拟点云数据 (300个点) ------
np.random.seed(123)
n = 300
x = np.random.uniform(0, 50, n)
y = np.random.uniform(0, 50, n)
z = np.random.uniform(0, 15, n)   # 高程
points = np.column_stack((x, y, z))

# ------ 2. 绘制 XY 平面投影 (俯视图) ------
plt.figure(figsize=(8, 6))
plt.scatter(points[:, 0], points[:, 1], 
            c=points[:, 2],           # 用颜色表示高程
            cmap='viridis',           # 颜色映射
            s=10,                     # 点大小
            alpha=0.8,
            edgecolors='none')

plt.colorbar(label='高程 (m)')        # 颜色条
plt.title("LiDAR 点云 XY 平面俯视图", fontsize=14)
plt.xlabel("X 坐标 (m)")
plt.ylabel("Y 坐标 (m)")
plt.grid(True, linestyle=':', alpha=0.5)
plt.axis('equal')                    # X、Y 轴比例相等，防止扭曲
plt.tight_layout()
plt.show()

# ------ 3. 子图：XY 和 XZ 投影 ------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# 左图：XY 俯视图（同上）
sc1 = ax1.scatter(points[:, 0], points[:, 1], c=points[:, 2], 
                  cmap='viridis', s=8, alpha=0.8)
ax1.set_title("XY 平面 (俯视)")
ax1.set_xlabel("X (m)")
ax1.set_ylabel("Y (m)")
ax1.axis('equal')
ax1.grid(alpha=0.3)

# 右图：XZ 侧视图（观察高度剖面）
sc2 = ax2.scatter(points[:, 0], points[:, 2], c=points[:, 2], 
                  cmap='viridis', s=8, alpha=0.8)
ax2.set_title("XZ 平面 (侧视)")
ax2.set_xlabel("X (m)")
ax2.set_ylabel("Z (m)")
ax2.grid(alpha=0.3)
# 这里 Y 轴为高程，不用 equal

fig.colorbar(sc1, ax=[ax1, ax2], label='高程 (m)')
plt.tight_layout()
plt.show()
# ------ 4. 高亮高植被点 ------
plt.figure(figsize=(8, 6))
# 先画所有点（灰色背景）
plt.scatter(points[:, 0], points[:, 1], c='lightgray', s=5, alpha=0.5, label='全点云')

# 筛选高程 > 10 m 的点
high_mask = points[:, 2] > 10
high_points = points[high_mask]
plt.scatter(high_points[:, 0], high_points[:, 1], 
            c='red', s=20, alpha=0.8, edgecolors='black', linewidth=0.3,
            label='高程 > 10 m')

plt.title("高植被点分布（高程 > 10 m）")
plt.xlabel("X (m)")
plt.ylabel("Y (m)")
plt.legend()
plt.axis('equal')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
import numpy as np
import matplotlib.pyplot as plt

# 数据准备
np.random.seed(20240507)
n = 500
x = np.random.uniform(0, 60, n)
y = np.random.uniform(0, 40, n)
z = np.random.uniform(0, 20, n)
points = np.column_stack((x, y, z))

# 图形
fig, ax = plt.subplots(figsize=(10, 7))
sc = ax.scatter(points[:,0], points[:,1], c=points[:,2], 
                cmap='terrain', s=15, alpha=0.8, edgecolors='none')
cbar = plt.colorbar(sc, ax=ax, shrink=0.8)
cbar.set_label('高程 (m)', fontsize=11)

# 统计信息以文本形式放在图上
stats_text = (f"点数: {n}\n"
              f"X: [{x.min():.1f}, {x.max():.1f}] m\n"
              f"Y: [{y.min():.1f}, {y.max():.1f}] m\n"
              f"Z: [{z.min():.1f}, {z.max():.1f}] m\n"
              f"Z 均值: {z.mean():.2f} m\n"
              f"Z 标准差: {z.std():.2f} m")
ax.text(0.95, 0.95, stats_text, transform=ax.transAxes, verticalalignment='top',
        horizontalalignment='right', fontsize=10, family='monospace',
        bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

ax.set_title("样地点云俯视图", fontsize=14)
ax.set_xlabel("X 坐标 (m)")
ax.set_ylabel("Y 坐标 (m)")
ax.axis('equal')
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("lidar_plot.png", dpi=150)   # 保存高清图
plt.show()