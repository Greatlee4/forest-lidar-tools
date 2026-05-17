def build_point_dict(filename):
    """从文件读取并建立 {点ID: (x,y,z)} 字典"""
    point_dict = {}
    with open(filename, "r") as f:
        for i, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            x, y, z = map(float, line.split(","))
            point_id = f"P{i:03d}"   # 例如 P001, P002
            point_dict[point_id] = (x, y, z)
    return point_dict

def query_point(point_dict):
    """交互式查询点坐标"""
    while True:
        pid = input("请输入点ID（如 P001），输入 q 退出：").strip()
        if pid.lower() == 'q':
            break
        if pid in point_dict:
            x, y, z = point_dict[pid]
            print(f"  {pid}: 坐标({x:.2f}, {y:.2f}, {z:.2f})")
        else:
            print("  未找到该点ID，请重试。")

def list_high_points(point_dict, threshold=8.5):
    """列出高程大于阈值的所有点"""
    high = {pid: (x,y,z) for pid, (x,y,z) in point_dict.items() if z > threshold}
    print(f"\n高程 > {threshold} 的点共 {len(high)} 个：")
    for pid, (x,y,z) in high.items():
        print(f"  {pid}: ({x:.2f}, {y:.2f}, {z:.2f})")
    return high

# ----- 主程序 -----
filename = "pointcloud.txt"
point_dict = build_point_dict(filename)
print(f"已导入 {len(point_dict)} 个点。")

# 1. 列表高层点
list_high_points(point_dict, 8.5)

# 2. 交互查询（可自己输入试试）
print("\n现在进行交互查询：")
query_point(point_dict)