import math

def distance(x, y, z):
    """计算点 (x, y, z) 到原点 (0,0,0) 的欧氏距离"""
    return math.sqrt(x**2 + y**2 + z**2)


input_file = "pointcloud.txt"
points = []
with open(input_file, "r") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        x_str, y_str, z_str = line.split(",")
        x = float(x_str)
        y = float(y_str)
        z = float(z_str)
        points.append((x, y, z))

print(f"从 {input_file} 读取了 {len(points)} 个点")


output_lines = []
for i, (x, y, z) in enumerate(points, start=1):
    dist = distance(x, y, z)
    # 构造一行输出：点号，原始坐标，距离
    output_lines.append(f"Point{i},{x},{y},{z},{dist:.3f}")
print("处理完成，已计算每个点的距离")

# ---------- 3. 写入 ----------
output_file = "distance_output.txt"
with open(output_file, "w") as f:
    # 先写一个表头
    f.write("PointID,X,Y,Z,Distance\n")
    for line in output_lines:
        f.write(line + "\n")

print(f"结果已写入 {output_file}")