import laspy
import sys

# 读取刚刚生成的示例文件
las_file_path = "data/sample.las"

try:
    with laspy.open(las_file_path) as f:
        header = f.header
        print("========== LAS 文件头信息 ==========")
        # 文件版本 (如 "1.2")[reference:2]
        print(f"文件版本: {header.version}")
        
        # 点格式 ID[reference:3]
        print(f"点格式: {header.point_format.id}")
        
        # 总点数[reference:4]
        print(f"总点数: {header.point_count}")
        
        # 坐标范围 (缩放因子已内置为 .x/.y/.z，这里直接用已有数据)
        # 从 points 中获取实际范围:
        all_points = f.read()
        print(f"\n(读取到的点数: {len(all_points)})")
        print(f"X 范围: [{all_points.x.min():.3f}, {all_points.x.max():.3f}]")
        print(f"Y 范围: [{all_points.y.min():.3f}, {all_points.y.max():.3f}]")
        print(f"Z 范围: [{all_points.z.min():.3f}, {all_points.z.max():.3f}]")

except FileNotFoundError:
    print(f"错误：文件 {las_file_path} 不存在，请检查路径。")

print("=====================================")