import numpy as np
import laspy

num = 1000
x = np.random.uniform(0, 100, num)
y = np.random.uniform(0, 100, num)
z = np.random.uniform(0, 25, num)

# 2. 构建 LasData 对象 (point_format=3 包含 gps_time + rgb)
header = laspy.LasHeader(version="1.2", point_format=3)
header.offsets = [x.min(), y.min(), z.min()]
header.scales = [0.001, 0.001, 0.001]
las = laspy.LasData(header)

las.x, las.y, las.z = x, y, z
las.classification = np.zeros(num, dtype=np.uint8)

# 3. 写入文件
las.write("data/sample.las")
print("已生成 sample.las")