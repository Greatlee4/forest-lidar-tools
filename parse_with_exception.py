def parse_pointcloud(filename):
    points = []
    error_lines = 0
    try:
        with open(filename, "r") as f:
            for line_num, line in enumerate(f, start=1):
                line = line.strip()
                if not line:
                    continue
                try:
                    x, y, z = map(float, line.split(","))
                    points.append((x, y, z))
                except (ValueError, TypeError) as e:
                    print(f"警告：第 {line_num} 行格式错误，跳过。内容：'{line}' 错误：{e}")
                    error_lines += 1
    except FileNotFoundError:
        print(f"文件 '{filename}' 不存在。")
        return None, 0
    else:
        print(f"成功读取 {len(points)} 个点，跳过 {error_lines} 行。")
    return points, error_lines

pts, errs = parse_pointcloud("pointcloud.txt")
if pts:
    print("点云坐标示例:", pts[:3])