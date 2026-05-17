import os
import glob

def stats_for_file(filename):
    """返回点数和平均高程"""
    with open(filename, "r") as f:
        lines = [line for line in f if line.strip()]
    if not lines:
        return 0, 0.0
    z_sum = 0
    for line in lines:
        parts = line.strip().split(",")
        z_sum += float(parts[2])
    return len(lines), z_sum / len(lines)

# 列出当前文件夹下所有 plot*.txt
file_pattern = "pointcloud.txt"
files = glob.glob(file_pattern)

if not files:
    print("未找到 pointcloud.txt 文件，请先准备数据。")
else:
    results = []
    for f in files:
        count, avg_z = stats_for_file(f)
        results.append((f, count, avg_z))
        print(f"{f}: {count} 点, 平均高程 {avg_z:.2f}")

    # 写入汇总 CSV
    with open("plot_summary.csv", "w") as f:
        f.write("文件名,点数,平均高程\n")
        for name, cnt, avg in results:
            f.write(f"{name},{cnt},{avg:.3f}\n")
    print("\n汇总已保存至 plot_summary.csv")