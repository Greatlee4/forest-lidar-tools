dbh_list = [23, 15, 32, 8, 27, 19, 31, 12, 40, 22]

# 初始化计数器
big = 0
medium = 0
small = 0

for dbh in dbh_list:
    if dbh >= 30:
        big += 1
    elif dbh >= 15:
        medium += 1
    else:
        small += 1

# 用 f-string 格式化输出统计结果
print(f"样地总株数：{len(dbh_list)}")
print(f"大树（≥30 cm）：{big} 棵")
print(f"中树（15-29 cm）：{medium} 棵")
print(f"小树（<15 cm）：{small} 棵")