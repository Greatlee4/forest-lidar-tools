import numpy as np
import laspy
import matplotlib.pyplot as plt

# 设置中文字体（若需要显示中文标签）
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial']
plt.rcParams['axes.unicode_minus'] = False

# 读取文件
try:
    las = laspy.read("data/classified.las")
except FileNotFoundError:
    print("错误：找不到 data/classified.las，请先运行 create_classified_las.py 生成测试数据。")
    exit()

# 类别名称映射（只列出常见的）
class_names = {
    0: "未分类", 1: "未分配", 2: "地面", 3: "低矮植被",
    4: "中等植被", 5: "高植被", 6: "建筑", 7: "噪声",
    # 可根据需要扩展
}

# 统计每个分类码的数量
unique, counts = np.unique(las.classification, return_counts=True)
print("========== 分类统计 ==========")
for cls, cnt in zip(unique, counts):
    name = class_names.get(cls, f"未知({cls})")
    print(f"{name}: {cnt} 个点 ({cnt/len(las)*100:.1f}%)")

# 绘制饼图
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# 左边：饼图
labels = [class_names.get(c, f"未知({c})") for c in unique]
colors = plt.cm.Set3(np.linspace(0, 1, len(unique)))
explode = [0.05] * len(unique)  # 稍微突出每一块
ax1.pie(counts, labels=labels, autopct='%1.1f%%',
        startangle=140, colors=colors, explode=explode, shadow=False)
ax1.set_title("LAS 点云分类分布（饼图）")

# 右边：柱状图，更直观比较数量
ax2.bar(labels, counts, color=colors, edgecolor='black')
ax2.set_ylabel("点数")
ax2.set_title("LAS 点云分类分布（柱状图）")
for i, v in enumerate(counts):
    ax2.text(i, v + max(counts)*0.01, str(v), ha='center', fontsize=9)

plt.tight_layout()
plt.show()