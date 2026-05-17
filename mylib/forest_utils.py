# forest_utils.py
"""林业计算常用函数库"""

import math

def calc_biomass(dbh, height, a=0.1, b=2.0, c=1.0):
    """
    计算单木生物量
    dbh: 胸径 (cm)
    height: 树高 (m)
    a, b, c: 模型参数，默认值仅为示例
    返回: 生物量 (kg)
    """
    return a * (dbh ** b) * (height ** c)

def calc_volume(dbh, height, form_factor=0.5):
    """计算树干材积 (m³)，使用形数法"""
    radius_m = dbh / 200.0
    basal_area = math.pi * (radius_m ** 2)
    return form_factor * basal_area * height

def classify_dbh(dbh_list):
    """根据胸径列表返回大树、中树、小树的数量"""
    big = medium = small = 0
    for d in dbh_list:
        if d >= 30:
            big += 1
        elif d >= 15:
            medium += 1
        else:
            small += 1
    return big, medium, small

def distance(x, y, z):
    """计算点到原点的欧氏距离"""
    return math.sqrt(x**2 + y**2 + z**2)