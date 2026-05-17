import forest_utils as fu
import numpy as np

# 测试统计
pts = np.random.rand(100, 3)
print(fu.point_cloud_stats(pts))

# 测试裁剪
cropped, _ = fu.crop_point_cloud(pts, x_range=(0.2, 0.8))
print(f"裁剪后数量: {cropped.shape[0]}")

# 如果已有文件，测试 LAS 相关
# fu.export_las_to_txt('data/cropped_area.las', 'data/test_export.txt')
# total, stats = fu.batch_count_points('data/batch')
# print(total)