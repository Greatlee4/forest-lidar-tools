import sys
import numpy as np

sys.path.append(r"C:\Users\lenovo\Desktop\Python\mylib")
from numpy_helpers import point_stats 

def load_pointcloud(filename):
    """从TXT加载点云，返回NumPy数组 (N,3)"""
    try:
        points = np.loadtxt(filename, delimiter=',')
        if points.ndim == 1:
            points = points.reshape(-1, 3)
        print(f"成功加载 {points.shape[0]} 个点")
        return points
    except Exception as e:
        print(f"加载文件失败: {e}")
        sys.exit(1)

def calculate_stand_factors(points):
    """计算林分因子，返回统计字典"""
    n = points.shape[0]
    x, y, z = points[:, 0], points[:, 1], points[:, 2]

    # 坐标范围
    x_min, x_max = x.min(), x.max()
    y_min, y_max = y.min(), y.max()
    z_min, z_max = z.min(), z.max()
    z_mean = z.mean()
    z_std = z.std()

    # 样地面积（矩形）
    area = (x_max - x_min) * (y_max - y_min)
    density = n / area if area > 0 else 0

    # 高程阈值（>5m 视为植被点，可调整）
    veg_threshold = 5.0
    veg_points = points[z > veg_threshold]
    veg_ratio = len(veg_points) / n * 100 if n > 0 else 0

    return {
        '总点数': n,
        'X范围': (x_min, x_max),
        'Y范围': (y_min, y_max),
        'Z范围': (z_min, z_max),
        '平均高程': z_mean,
        '高程标准差': z_std,
        '样地面积(平方米)': area,
        '点密度(点/平方米)': density,
        f'高程>{veg_threshold}m点数': len(veg_points),
        f'植被点占比(%)': veg_ratio
    }

def print_report(factors):
    """在终端打印格式化的报告"""
    print("\n" + "="*40)
    print("         林分因子统计报告")
    print("="*40)
    for key, value in factors.items():
        if isinstance(value, tuple):
            print(f"{key}: [{value[0]:.2f}, {value[1]:.2f}]")
        elif isinstance(value, float):
            print(f"{key}: {value:.2f}")
        else:
            print(f"{key}: {value}")
    print("="*40)

def save_report(factors, filename="stand_report.txt"):
    """保存报告到文本文件"""
    with open(filename, "w", encoding="utf-8") as f:
        f.write("林分因子统计报告\n")
        f.write("="*40 + "\n")
        for key, value in factors.items():
            if isinstance(value, tuple):
                f.write(f"{key}: [{value[0]:.2f}, {value[1]:.2f}]\n")
            elif isinstance(value, float):
                f.write(f"{key}: {value:.2f}\n")
            else:
                f.write(f"{key}: {value}\n")
    print(f"报告已保存至 {filename}")

def main():
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    else:
        filename = "pointcloud.txt"   # 默认文件名

    print(f"正在处理文件: {filename}")
    points = load_pointcloud(filename)
    factors = calculate_stand_factors(points)
    print_report(factors)
    save_report(factors)

if __name__ == "__main__":
    main()