"""冠层高度模型（CHM）基础参数计算脚本。

该脚本读取 LAS 文件，提取地面点，计算归一化冠层高度，
并输出最大值、平均值、百分位数等统计指标，结果保存为 CSV 文件。
"""

import csv
# pylint: disable=import-error
import laspy
import numpy as np


def calc_chm_params(las_path, ground_class=2, percentiles=(25, 50, 75, 90, 95)):
    """计算冠层高度统计参数。

    从 LAS 文件中提取地面点（默认分类码为2），以地面点 Z 坐标的中位数
    作为地面高程，计算所有点相对地面的高度，并返回统计字典。

    Args:
        las_path: LAS 文件路径。
        ground_class: 地面点的分类码，默认为 2。
        percentiles: 需要计算的高度百分位数，默认为 (25, 50, 75, 90, 95)。

    Returns:
        包含各项统计指标的字典。
    """
    las = laspy.read(las_path)
    ground_mask = las.classification == ground_class
    ground_pts = las.xyz[ground_mask]
    if len(ground_pts) == 0:
        raise ValueError("未找到地面点，检查分类码是否正确。")

    ground_elev = np.median(ground_pts[:, 2])
    heights = las.xyz[:, 2] - ground_elev

    stats = {
        '总点数': len(las.points),
        '地面点数': len(ground_pts),
        '地面高程(m)': round(ground_elev, 2),
        '冠层高度最大值(m)': round(np.max(heights), 2),
        '冠层高度最小值(m)': round(np.min(heights), 2),
        '冠层高度平均值(m)': round(np.mean(heights), 2),
        '冠层高度标准差(m)': round(np.std(heights), 2),
        '冠层高度中位数(m)': round(np.median(heights), 2),
    }
    for p in percentiles:
        stats[f'高度{p}%分位数(m)'] = round(np.percentile(heights, p), 2)
    return stats


def save_stats_to_csv(stats_dict, csv_path):
    """将统计字典保存为 CSV 文件。

    Args:
        stats_dict: 包含统计指标的字典。
        csv_path: 输出 CSV 文件路径。
    """
    with open(csv_path, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['指标', '值'])
        for key, value in stats_dict.items():
            writer.writerow([key, value])
    print(f"统计结果已保存至 CSV: {csv_path}")


def save_stats_to_excel(stats_dict, excel_path):
    """保存为 Excel 文件（需要 openpyxl 库）。

    Args:
        stats_dict: 统计字典。
        excel_path: 输出 Excel 路径。
    """
    # pylint: disable=import-outside-toplevel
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


if __name__ == "__main__":
    LAS_FILE = "data/classified.las"
    OUTPUT_CSV = "chm_stats.csv"
    OUTPUT_EXCEL = None  # 如需 Excel 输出，改为 "chm_stats.xlsx"

    try:
        stats = calc_chm_params(LAS_FILE)

        print("\n" + "=" * 40)
        print("       冠层高度统计报告")
        print("=" * 40)
        for key, value in stats.items():
            print(f"{key:　<10}: {value}")
        print("=" * 40)

        save_stats_to_csv(stats, OUTPUT_CSV)

        if OUTPUT_EXCEL:
            save_stats_to_excel(stats, OUTPUT_EXCEL)

    except FileNotFoundError:
        print(f"错误：找不到文件 '{LAS_FILE}'。请确认路径是否正确。")
    except Exception as e:
        print(f"运行出错: {e}")
