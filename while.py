dbh = -1   # 初始值设为非法

while dbh <= 0:
    user_input = input("请输入一个正数的胸径（厘米）：")
    dbh = float(user_input)
    if dbh <= 0:
        print("输入无效，胸径必须大于 0，请重新输入。")

print(f"您输入的胸径是 {dbh} 厘米，已记录。")

year = 0

while dbh < 30:
    dbh += 2.5          # 每年增长
    year += 1
    print(f"第 {year} 年后，胸径为 {dbh:.1f} 厘米")

print(f"\n共需 {year} 年，胸径达到 {dbh:.1f} 厘米，成为大树！")