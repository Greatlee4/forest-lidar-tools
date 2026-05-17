import numpy as np

# ---------- 1. 生成模拟点云 ----------
np.random.seed(42)  # 可复现
n = 500
# 样地范围：X 0~50 m, Y 0~50 m, Z 0~15 m（树冠及地面）
x = np.random.uniform(0, 50, n)
y = np.random.uniform(0, 50, n)
z = np.random.uniform(0, 15, n)

# 组合成数组 (n, 3)
points = np.column_stack((x, y, z))
print("原始点云形状:", points.shape)

# ---------- 2. 基本统计 ----------
print("\n===== 点云概况 =====")
print(f"总点数: {points.shape[0]}")
print(f"X 范围: [{points[:,0].min():.2f}, {points[:,0].max():.2f}]")
print(f"Y 范围: [{points[:,1].min():.2f}, {points[:,1].max():.2f}]")
print(f"Z 范围: [{points[:,2].min():.2f}, {points[:,2].max():.2f}]")
print(f"Z 平均高程: {np.mean(points[:,2]):.2f} m")
print(f"Z 标准差: {np.std(points[:,2]):.2f} m")

# ---------- 3. 筛选胸径测量高度点 (1.2 m ~ 1.4 m) ----------
# 布尔条件：1.2 <= Z <= 1.4
dbh_mask = (points[:, 2] >= 1.2) & (points[:, 2] <= 1.4)
dbh_points = points[dbh_mask]   # 符合条件的点

print(f"\n===== 胸径高度点 (1.2-1.4 m) =====")
print(f"数量: {dbh_points.shape[0]}")
if dbh_points.size > 0:
    print(f"X 范围: [{dbh_points[:,0].min():.2f}, {dbh_points[:,0].max():.2f}]")
    print(f"Y 范围: [{dbh_points[:,1].min():.2f}, {dbh_points[:,1].max():.2f}]")
    # 计算平面中心（可能是树干位置）
    center_x = np.mean(dbh_points[:, 0])
    center_y = np.mean(dbh_points[:, 1])
    print(f"胸径高度点的平面中心: X={center_x:.2f} m, Y={center_y:.2f} m")
else:
    print("没有点落在该高度区间。可调整随机种子或增大取样量。")

# ---------- 4. 高程分层统计 ----------
# 定义层：地面 <0.5, 灌木 0.5-3, 低层冠层 3-8, 高层冠层 8-15
bins = [0, 0.5, 3, 8, 15]
labels = ["地面", "灌木", "低层冠层", "高层冠层"]
# 使用 np.digitize 或手动循环统计，这里用循环演示
print("\n===== 高程分层统计 =====")
for i in range(len(bins)-1):
    low, high = bins[i], bins[i+1]
    count = np.sum((z >= low) & (z < high))
    print(f"{labels[i]:6s} ({low:5.1f}~{high:5.1f} m): {count:3d} 个点")

# 也可用 np.histogram
hist, edges = np.histogram(z, bins=bins)
print("\n(np.histogram 结果):", hist)

# ---------- 5. 输出报告到文件 (回顾文件写入) ----------
output_file = "lidar_report.txt"
with open(output_file, "w", encoding="utf-8") as f:
    f.write("点云分析报告\n")
    f.write(f"总点数: {n}\n")
    f.write(f"Z 范围: [{z.min():.2f}, {z.max():.2f}]\n")
    f.write(f"胸径高度点数量: {dbh_points.shape[0]}\n")
    if dbh_points.size > 0:
        f.write(f"平面中心: ({center_x:.2f}, {center_y:.2f})\n")
print(f"\n报告已保存至 {output_file}")

# 故意生成一些负数点
points_with_neg = np.random.uniform(-2, 15, (10, 3))
points_with_neg[:, 2] = np.random.uniform(-1, 15, 10)
print("处理前 Z 最小值:", points_with_neg[:, 2].min())
points_with_neg[:, 2] = np.where(points_with_neg[:, 2] < 0, 0, points_with_neg[:, 2])
print("处理后 Z 最小值:", points_with_neg[:, 2].min())