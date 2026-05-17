import numpy as np
import laspy

def crop_las(input_las_path, output_las_path, x_range, y_range, z_range):
    """
    按空间范围裁剪点云并保存为新的 LAS 文件。
    
    参数:
        input_las_path: 输入 LAS 文件路径
        output_las_path: 输出裁剪后 LAS 文件路径
        x_range: (x_min, x_max) 元组
        y_range: (y_min, y_max) 元组
        z_range: (z_min, z_max) 元组
    """
    # 1. 读取 LAS 文件
    las = laspy.read(input_las_path)
    print(f"原始点数: {len(las.points)}")
    
    # 2. 构建布尔掩码（所有条件需同时满足）
    mask = (
        (las.x >= x_range[0]) & (las.x <= x_range[1]) &
        (las.y >= y_range[0]) & (las.y <= y_range[1]) &
        (las.z >= z_range[0]) & (las.z <= z_range[1])
    )
    
    # 3. 应用掩码，提取子集
    cropped_las = las[mask]   # laspy 支持直接索引，返回一个新的 LasData
    print(f"裁剪后点数: {len(cropped_las.points)}")
    
    if len(cropped_las.points) == 0:
        print("警告：裁剪范围内没有点，未生成输出文件。")
        return
    
    # 4. 保存裁剪后的点云
    cropped_las.write(output_las_path)
    print(f"已保存裁剪点云至: {output_las_path}")

# ========== 使用示例 ==========
if __name__ == "__main__":
    # 假设我们已有 data/classified.las 或 data/sample.las
    input_file = "data/classified.las"
    output_file = "data/cropped_area.las"
    
    # 定义要裁剪的空间范围（单位与 LAS 坐标一致，此处为米）
    # 例如，取 X: 20~60, Y: 20~60, Z: 2~10 的区域
    x_range = (20, 60)   # 最小/最大 X
    y_range = (20, 60)
    z_range = (2, 10)    # 去除地面点和过高点
    
    crop_las(input_file, output_file, x_range, y_range, z_range)

