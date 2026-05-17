import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import numpy as np
import laspy
from data.downsample_and_filter import random_downsample


def z_filter(z):
    """
    Filters out the z-values that are not within the range of 0.0 to 1.0.
    """
    mask = (z >= 0.0) & (z <= 1.0)
    return z[mask]


if __name__ == "__main__":
    las = laspy.read("data/classified.las")
    points = np.vstack((las.x, las.y, las.z)).transpose()
    filtered_points = z_filter(points[:, 2])
    downsampled_points = random_downsample(filtered_points, 100000)
    with laspy.open("data/filtered_points.las", mode="w") as writer:
        header = laspy.LasHeader(point_format=0)
        writer.write_header(header)
        writer.write_points(downsampled_points)

    np.save("data/downsampled_points.npy", downsampled_points)

    print(f"原始点数: {points.shape[0]}")
    print(f"过滤后的点数: {filtered_points.shape[0]}")
    print(f"下采样后的点数: {downsampled_points.shape[0]}")
