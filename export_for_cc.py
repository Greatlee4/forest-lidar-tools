import numpy as np
import laspy

def export_las_to_txt(las_path, txt_path, delimiter=',', include_class=False):
    las = laspy.read(las_path)
    points = np.vstack((las.x, las.y, las.z)).T

    if include_class and hasattr(las, 'classification'):
        # 转换为普通 numpy 数组，确保 reshape 可用
        class_arr = np.asarray(las.classification)
        if class_arr.ndim == 1:
            class_col = class_arr.reshape(-1, 1)
        else:
            class_col = class_arr
        data = np.hstack((points, class_col))
        header_line = f"X{delimiter}Y{delimiter}Z{delimiter}Classification"
    else:
        data = points
        header_line = f"X{delimiter}Y{delimiter}Z"

    fmt = ['%.3f'] * data.shape[1]
    np.savetxt(txt_path, data, delimiter=delimiter, header=header_line,
               comments='', fmt=fmt)
    print(f"已导出 {data.shape[0]} 个点到 {txt_path}")

if __name__ == "__main__":
    # 确保在桌面 Python 文件夹执行，data 是子文件夹
    export_las_to_txt("data/cropped_area.las", "data/cropped_area.txt", delimiter=' ')
    export_las_to_txt("data/cropped_area.las", "data/cropped_area.csv", delimiter=',', include_class=True)