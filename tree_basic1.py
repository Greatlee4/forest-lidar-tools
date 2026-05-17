class Tree:
    def __init__(self, dbh, height, species="Unknown"):
        self.dbh = dbh          # 把参数 dbh 赋值给实例属性 dbh
        self.height = height
        self.species = species

# 创建对象时必须传入 dbh 和 height（species 有默认值）
t1 = Tree(23.5, 15.2, "Oak")
t2 = Tree(18.0, 12.5)   # species 使用默认值 "Unknown"

print(t1.species, t1.dbh)
print(t2.species, t2.dbh)

class Demo:
    def show_id(self):
        print("我的 ID 是:", id(self))

d = Demo()
d.show_id()       # 输出对象 d 的内存地址
print(id(d))      # 同一个地址