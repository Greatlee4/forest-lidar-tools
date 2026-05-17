import os
import laspy

def count_points_in_folder(folder_path, extension=".las"):
    """遍历文件夹，打印每个 LAS 文件的点数，并返回总点数"""
    if not os.path.exists(folder_path):
        print(f"文件夹不存在: {folder_path}")
        return 0, {}
    
    files = os.listdir(folder_path)
    # 过滤出指定扩展名的文件
    las_files = [f for f in files if f.lower().endswith(extension)]
    
    if not las_files:
        print(f"在 {folder_path} 中未找到任何 {extension} 文件")
        return 0, {}
    
    total_points = 0
    file_stats = {}
    print(f"====== 批量处理文件夹: {folder_path} ======")
    print(f"找到 {len(las_files)} 个 {extension} 文件\n")
    for filename in las_files:
        full_path = os.path.join(folder_path, filename)
        try:
            with laspy.open(full_path) as f:
                point_count = f.header.point_count
                file_stats[filename] = point_count
                total_points += point_count
                print(f"{filename:20s} : {point_count:6d} 点")
        except Exception as e:
            print(f"{filename:20s} : 读取失败 ({e})")
    
    print(f"\n{'总计':20s} : {total_points:6d} 点")
    return total_points, file_stats

def batch_crop_and_save(folder_path, output_folder, x_range, y_range, z_range):
    """
    对文件夹内所有 LAS 文件进行裁剪并保存到输出文件夹。
    演示：把上午的裁剪函数用到批量上。
    """
    from crop_las import crop_las   # 确保上午的函数可导入
    os.makedirs(output_folder, exist_ok=True)
    
    files = [f for f in os.listdir(folder_path) if f.lower().endswith('.las')]
    for filename in files:
        input_path = os.path.join(folder_path, filename)
        output_path = os.path.join(output_folder, f"cropped_{filename}")
        print(f"正在处理 {filename} ...")
        crop_las(input_path, output_path, x_range, y_range, z_range)

# ========== 主程序 ==========
if __name__ == "__main__":
    # 1. 统计批量文件夹中的点云信息
    folder = "data/batch"   # 请确保已生成这些文件
    total, stats = count_points_in_folder(folder)
    
    # 2. （可选）如果已实现上午的 crop_las 函数，可取消注释以下行进行批量裁剪
    # batch_crop_and_save(folder, "data/batch_cropped", (30, 70), (30, 70), (2, 15))