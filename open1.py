with open("txt1.txt", "r", encoding="utf-8") as f:
    content = f.read()
print("===== read() 读取整个文件 =====")
print(content)
print("类型:", type(content)) 

with open("txt1.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
print("\n===== readlines() 读取所有行 =====")
print(lines)                    # 每行末尾带换行符 \n
# 去除每行的换行符
clean_lines = [line.strip() for line in lines]
print("去除换行符后:", clean_lines)

print("\n===== 迭代文件对象 =====")
with open("txt1.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()   # 去掉换行符和首尾空格
        if line:               # 忽略空行
            print("处理行:", line)
            # 拆分字符串并转成浮点数
            parts = line.split(",")
            x, y, z = float(parts[0]), float(parts[1]), float(parts[2])
            print(f"  坐标: X={x:6.2f}, Y={y:6.2f}, Z={z:6.2f}")

