def load_point_cloud(filename):
    points = []
    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            x, y, z = map(float, line.split(","))
            points.append((x, y, z))
    return points

cloud = load_point_cloud("txt1.txt")
print(f"读取到 {len(cloud)} 个点")
for i, (x, y, z) in enumerate(cloud, start=1):
    print(f"点{i}: ({x}, {y}, {z})")


avg_z = sum(p[2] for p in cloud) / len(cloud)
print(f"平均高程：{avg_z:.2f}")