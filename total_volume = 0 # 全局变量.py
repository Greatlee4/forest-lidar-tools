def classify_dbh(dbh_list):
    """
    根据胸径列表统计大树、中树、小树数量
    分类标准：
        大树 >= 30 cm
        中树 15 - 29 cm
        小树 < 15 cm
    返回：三个数值（big, medium, small）
    """
    big = medium = small = 0
    for dbh in dbh_list:
        if dbh >= 30:
            big += 1
        elif dbh >= 15:
            medium += 1
        else:
            small += 1
    return big, medium, small   # 返回多个值，会自动打包为元组

# ----- 使用函数 -----
data1 = [23, 15, 32, 8, 27, 19]
data2 = [40, 35, 22, 18, 10]

for i, data in enumerate([data1, data2], start=1):
    b, m, s = classify_dbh(data)   # 解包接收
    print(f"=== 样地 {i} ===")
    print(f"大树: {b} 棵")
    print(f"中树: {m} 棵")
    print(f"小树: {s} 棵")
    print()