import math

class Tree:
    def __init__(self, dbh, height, species="Unknown", form_factor=0.5):
        self.dbh = dbh               # 胸径（厘米）
        self.height = height         # 树高（米）
        self.species = species
        self.form_factor = form_factor  # 形数，通常 0.4~0.6

    def calc_volume(self):
        """计算树干材积（立方米），使用形数法"""
        radius_m = self.dbh / 200.0      # 厘米 → 米，并取半径
        basal_area = math.pi * (radius_m ** 2)
        volume = self.form_factor * basal_area * self.height
        return volume

    def describe(self):
        """返回树木信息的描述字符串"""
        vol = self.calc_volume()
        return (f"{self.species}树，胸径{self.dbh}cm，"
                f"树高{self.height}m，材积约{vol:.4f}m³")

# 创建两棵树
tree1 = Tree(dbh=23.5, height=15.2, species="Oak")
tree2 = Tree(dbh=18.0, height=12.5, species="Pine", form_factor=0.48)

# 调用方法
print(tree1.describe())
print(tree2.describe())

# 直接获取材积
vol1 = tree1.calc_volume()
vol2 = tree2.calc_volume()
print(f"Oak 材积: {vol1:.4f} m³")
print(f"Pine 材积: {vol2:.4f} m³")