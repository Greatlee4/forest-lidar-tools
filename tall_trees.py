heights = [12.5, 16.8, 14.2, 18.1, 11.0, 15.9, 20.3]

# 传统方法
tall_trees_trad = []
for h in heights:
    if h > 15:
        tall_trees_trad.append(h)
print("传统方法筛选 >15m:", tall_trees_trad)

# 列表推导式（一行代码）
tall_trees = [h for h in heights if h > 15]
print("列表推导式筛选 >15m:", tall_trees)

# 单位转换并筛选：小于15米的树高（只保留转换后的值）
heights_ft = [h * 3.28084 for h in heights if h < 15]
print("小于15米的树高(英尺):", [round(v, 2) for v in heights_ft])

# 同时保留原值和转换值（生成元组列表）
heights_info = [(h, round(h * 3.28084, 2)) for h in heights]
print("树高(米, 英尺):", heights_info)

points = [(12.5, 45.6, 7.8), (23.4, 56.7, 8.9), (34.5, 67.8, 9.0), (41.2, 78.3, 6.7)]
# 提取 Z 并筛选 >8
high_z = [p[2] for p in points if p[2] > 8]
print("Z>8 的高程:", high_z)

# 将树高分为'高'和'低'两类，用字符串标记
labels = ["高" if h > 15 else "低" for h in heights]
print("高低标签:", labels)   # 输出: ['低', '高', '低', '高', '低', '高', '高']