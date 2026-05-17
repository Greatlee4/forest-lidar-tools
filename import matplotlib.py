import matplotlib.pyplot as plt
import numpy as np

# 1. 准备数据：一株树 5 年内的树高（米）
years = np.array([2019, 2020, 2021, 2022, 2023])
heights = np.array([2.1, 3.5, 5.2, 7.0, 9.2])

# 2. 创建图形
plt.figure(figsize=(8, 5))
plt.plot(years, heights, marker='o', linestyle='-', 
         color='forestgreen', linewidth=2, markersize=8,
         markerfacecolor='orange')

# 3. 添加标签和标题
plt.title("树木年高生长曲线", fontsize=14)
plt.xlabel("年份")
plt.ylabel("树高 (m)")
plt.grid(True, linestyle='--', alpha=0.6)

# 4. 显示每个点的数值
for x, y in zip(years, heights):
    plt.text(x, y + 0.2, f"{y:.1f}", ha='center')

plt.tight_layout()
plt.show()

import matplotlib.pyplot as plt
import numpy as np

# 生成30棵样本树的胸径和树高
np.random.seed(42)
dbh = np.random.uniform(10, 40, 30)         # 胸径 10-40 cm
height = 1.5 * np.sqrt(dbh) + np.random.normal(0, 1.5, 30)  # 粗略关系+噪声

plt.figure(figsize=(8, 5))
plt.scatter(dbh, height, c='darkgreen', alpha=0.7, 
            s=dbh*2,        # 点的大小与胸径成比例
            edgecolors='black', linewidth=0.5)

plt.title("样地树木胸径-树高散点图", fontsize=14)
plt.xlabel("胸径 (cm)")
plt.ylabel("树高 (m)")
plt.grid(True, alpha=0.3)

# 添加趋势线（简单线性拟合）
coeff = np.polyfit(dbh, height, 1)
trend = np.poly1d(coeff)
x_smooth = np.linspace(dbh.min(), dbh.max(), 100)
plt.plot(x_smooth, trend(x_smooth), 'r--', linewidth=1.5, label='趋势线')

plt.legend()
plt.tight_layout()
plt.show()