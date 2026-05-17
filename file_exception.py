filename = "data.txt"   # 故意用一个不存在的文件

try:
    with open(filename, "r") as f:
        content = f.read()
        print(content)
except FileNotFoundError:
    print(f"错误：文件 '{filename}' 不存在，请检查路径和文件名。")
except PermissionError:
    print(f"错误：没有权限读取文件 '{filename}'。")
except Exception as e:
    # 捕获其他所有异常，并打印具体信息
    print(f"发生了未知错误：{e}")
else:
    print("文件读取成功！")
finally:
    print("文件读取操作结束。")

def safe_division():
    try:
        a = float(input("请输入被除数："))
        b = float(input("请输入除数："))
        result = a / b
    except ValueError:
        print("输入无效，请输入数字。")
    except ZeroDivisionError:
        print("错误：除数不能为零。")
    else:
        print(f"结果：{a} / {b} = {result:.2f}")
    finally:
        print("计算结束。")

safe_division()