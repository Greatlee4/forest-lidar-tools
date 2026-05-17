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

def print_dbh_report(dbh_list, plot_name="样地"):
    """
    打印胸径统计报告，封装了分类和格式化逻辑
    """
    b, m, s = classify_dbh(dbh_list)
    total = len(dbh_list)
    print(f"======== {plot_name} 胸径报告 ========")
    print(f"总株数：{total}")
    print(f"大树（≥30 cm）：{b} 棵  占比 {b/total*100:.1f}%")
    print(f"中树（15-29 cm）：{m} 棵  占比 {m/total*100:.1f}%")
    print(f"小树（<15 cm）：{s} 棵  占比 {s/total*100:.1f}%")
    print("======================================")

# 直接调用报告函数
print_dbh_report([23, 15, 32, 8, 27, 19], "样地A")
print()
print_dbh_report([40, 35, 22, 18, 10], "样地B")



# 全局变量
site = "黑石山"

def show_site():
    # 局部变量，与外部的 site 无关（除非用 global）
    site = "白云岭"
    print("函数内部的 site:", site)

show_site()
print("函数外部的 site:", site)   # 仍然是最初的全局值