def classify_points(filename):
    # 读取点云
    points = []
    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            x, y, z = map(float, line.split(","))
            points.append((x, y, z))

    # 按高程分级统计
    low = mid = high = 0
    low_z, high_z = 7.0, 8.5
    for x, y, z in points:
        if z <= low_z:
            low += 1
        elif z <= high_z:
            mid += 1
        else:
            high += 1

    total = len(points)
    avg_z = sum(p[2] for p in points) / total if total else 0

    # 打印报告（用函数封装）
    print("======== 点云高程分级报告 ========")
    print(f"总点数：{total}")
    print(f"平均高程：{avg_z:.2f}")
    print(f"低层 (Z <= {low_z}): {low} 点  比例 {low/total*100:.1f}%")
    print(f"中层 ({low_z} < Z <= {high_z}): {mid} 点  比例 {mid/total*100:.1f}%")
    print(f"高层 (Z > {high_z}): {high} 点  比例 {high/total*100:.1f}%")
    print("====================================")
    return points

# 运行
classify_points("pointcloud.txt")