# 原始点云数据，三个点坐标用分号隔开，每个点内用逗号
raw_data = "12.3,45.6,7.8; 23.4,56.7,8.9; 34.5,67.8,9.0"

# 第一步：按分号分割成单个点字符串
points = raw_data.split("; ")
print("分割后的点字符串列表：", points)

# 第二步：遍历每个点，再按逗号分割并转换成浮点数
print("\n--- 解析结果 ---")
for i, point_str in enumerate(points, start=1):
    # 去除可能存在的首尾空格，然后按逗号分割
    parts = point_str.strip().split(",")
    if len(parts) != 3:
        print(f"点 {i} 格式错误，跳过")
        continue
    x = float(parts[0])
    y = float(parts[1])
    z = float(parts[2])
    # 用 f-string 格式化输出坐标，保留两位小数
    print(f"点 {i}: X={x:6.2f}, Y={y:6.2f}, Z={z:6.2f}")

# 第三步：将所有点的 Z 坐标提取出来，用 join 拼接成字符串
z_list = []
for point_str in points:
    parts = point_str.strip().split(",")
    if len(parts) == 3:
        z_list.append(parts[2])   # Z 坐标作为字符串保留
z_joined = ", ".join(z_list)
print(f"\n所有点的 Z 坐标串：{z_joined}")

# 第四步：f-string 的高级玩法（对齐与补零）
print("\n--- 表格样式输出 ---")
print(f"{'点号':<6} {'X':>8} {'Y':>8} {'Z':>8}")
print("-" * 32)
for i, point_str in enumerate(points, start=1):
    parts = point_str.strip().split(",")
    if len(parts) != 3:
        continue
    x, y, z = map(float, parts)   # 一次性转成浮点数
    print(f"{i:<6} {x:8.2f} {y:8.2f} {z:8.2f}")