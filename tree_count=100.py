tree_count=100
tree_height=12.9
print (type(tree_count))
print (type(tree_height) )

# 林分因子变量定义
tree_height = 15.5          # 平均树高，单位米 （float）
dbh = 23.4                  # 胸径，单位厘米 （float）
species = "Oak"             # 树种 （str）
plot_id = "B-07"            # 样地编号 （str）
tree_count = 56             # 株数 （int）
is_plantation = True        # 是否为人工林 （bool）

# 打印变量值
print("平均树高:", tree_height)
print("胸径:", dbh)
print("树种:", species)
print("样地编号:", plot_id)
print("株数:", tree_count)
print("是否人工林:", is_plantation)

# 用 type() 检查并打印每个变量的数据类型
print("\n--- 数据类型检查 ---")
print("tree_height 的类型:", type(tree_height))
print("dbh 的类型:", type(dbh))
print("species 的类型:", type(species))
print("plot_id 的类型:", type(plot_id))
print("tree_count 的类型:", type(tree_count))
print("is_plantation 的类型:", type(is_plantation))

# 类型转换练习：将胸径转换成整数，把株数变成字符串
dbh_int = int(dbh)
tree_count_str = str(tree_count)
print("\n--- 类型转换结果 ---")
print("dbh 转整数:", dbh_int, "类型:", type(dbh_int))
print("tree_count 转字符串:", tree_count_str, "类型:", type(tree_count_str))

float(tree_count)
