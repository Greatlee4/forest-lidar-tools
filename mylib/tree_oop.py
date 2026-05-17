# tree_oop.py
"""面向对象的树木模型"""

import math

class Tree:
    def __init__(self, dbh, height, species="Unknown", form_factor=0.5):
        self.dbh = dbh
        self.height = height
        self.species = species
        self.form_factor = form_factor

    def calc_volume(self):
        """计算材积"""
        r = self.dbh / 200.0
        basal_area = math.pi * r * r
        return self.form_factor * basal_area * self.height

    def is_large(self, threshold=30):
        """判断是否大树"""
        return self.dbh >= threshold

    def describe(self):
        vol = self.calc_volume()
        return f"{self.species}: DBH={self.dbh}cm, H={self.height}m, V={vol:.4f}m³"