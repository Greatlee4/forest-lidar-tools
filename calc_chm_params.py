import numpy as np
import laspy
import csv
import os

# ====================== 核心计算函数 ======================
def calc_chm_params(las_path, ground_class=2, z_percentiles=[25, 50, 75, 90, 95]):

    # 读取点云
    las = laspy.read(las_path)
    print(f"成功加载: {las_path}")
    print(f"总点数: {len(las.points)}")

    # 提取地面点
    ground_mask = las.classification == ground_class
    ground_points = las.xyz[ground_mask]
    if len(ground_points) == 0:
        raise ValueError("未找到地面点（classification == 2），请检查分类。")
    print(f"地面点数: {len(ground_points)}")

    # 计算地面高程（使用中位数，减少异常值影响）
    ground_elevation = np.median(ground_points[:, 2])
    print(f"地面高程 (中位数): {ground_elevation:.2f} m")

    # 所有点（含地面点）相对于地面的高度
    all_points = las.xyz
    heights = all_points[:, 2] - ground_elevation

    # 统计量
    max_h = np.max(heights)
    min_h = np.min(heights)
    mean_h = np.mean(heights)
    std_h = np.std(heights)
    median_h = np.median(heights)
    percentile_values = np.percentile(heights, z_percentiles)

    # 构建统计字典
    stats = {
        '总点数': len(las.points),
        '地面点数': len(ground_points),
        '地面高程(m)': round(ground_elevation, 2),
        '冠层高度最大值(m)': round(max_h, 2),
        '冠层高度最小值(m)': round(min_h, 2),
        '冠层高度平均值(m)': round(mean_h, 2),
        '冠层高度标准差(m)': round(std_h, 2),
        '冠层高度中位数(m)': round(median_h, 2),
    }
    for p, val in zip(z_percentiles, percentile_values):
        stats[f'高度{p}%分位数(m)'] = round(val, 2)

    return stats

# ====================== 结果输出函数 ======================
def save_stats_to_csv(stats_dict, csv_path):
    """将统计字典保存为 CSV 文件（两列：指标, 值）"""
    with open(csv_path, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['指标', '值'])
        for key, value in stats_dict.items():
            writer.writerow([key, value])
    print(f"统计结果已保存至 CSV: {csv_path}")

def save_stats_to_excel(stats_dict, excel_path):
    """保存为 Excel 文件（需要 openpyxl 库）"""
    try:
        import openpyxl
    except ImportError:
        print("缺少 openpyxl 库，请执行 'pip install openpyxl' 后重试。改为保存 CSV 文件。")
        csv_path = excel_path.replace('.xlsx', '.csv')
        save_stats_to_csv(stats_dict, csv_path)
        return

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "冠层高度统计"
    ws.append(['指标', '值'])
    for key, value in stats_dict.items():
        ws.append([key, value])
    wb.save(excel_path)
    print(f"统计结果已保存至 Excel: {excel_path}")

# ====================== 主程序 ======================
if __name__ == "__main__":
    # ---- 配置区（可修改） ----
    LAS_FILE = "data/classified.las"      # 输入 LAS 文件路径
    OUTPUT_CSV = "chm_stats.csv"          # 输出 CSV 文件名
    OUTPUT_EXCEL = None                   # 若要 Excel 输出，填写 "chm_stats.xlsx"
    # --------------------------

    try:
        # 1. 计算统计指标
        stats = calc_chm_params(LAS_FILE)

        # 2. 打印到终端
        print("\n" + "=" * 40)
        print("       冠层高度统计报告")
        print("=" * 40)
        for key, value in stats.items():
            print(f"{key:　<10}: {value}")
        print("=" * 40)

        # 3. 保存 CSV（必定执行）
        save_stats_to_csv(stats, OUTPUT_CSV)

        # 4. 可选：保存 Excel
        if OUTPUT_EXCEL:
            save_stats_to_excel(stats, OUTPUT_EXCEL)

    except FileNotFoundError:
        print(f"错误：找不到文件 '{LAS_FILE}'。请确认路径是否正确。")
    except Exception as e:
        print(f"运行出错: {e}")