import numpy as np

# 1. 从 Python 列表创建一维数组（向量）
heights = np.array([15.5, 18.2, 12.8, 21.0, 16.7])
print("树高数组:", heights)
print("类型:", type(heights))   # <class 'numpy.ndarray'>

# 2. 创建二维数组（矩阵）：假设3个样地，每样地2棵树胸径
dbh_matrix = np.array([[23.5, 18.0],
                       [30.1, 22.4],
                       [15.6, 19.8]])
print("胸径矩阵:\n", dbh_matrix)

# 3. 特殊数组
zeros = np.zeros(5)               # 全0一维数组
ones = np.ones((2, 3))            # 全1二维数组（2行3列）
ident = np.eye(3)                 # 3x3 单位矩阵
arange = np.arange(0, 10, 2)      # 类似range，从0到10步长2
linspace = np.linspace(0, 1, 5)   # 均分5个点：[0. 0.25 0.5 0.75 1.]

print("zeros:", zeros)
print("ones:\n", ones)
print("单位矩阵:\n", ident)
print("arange:", arange)
print("linspace:", linspace)

# 4. 随机数组（模拟测量数据）
random_heights = np.random.uniform(10.0, 25.0, 10)
print("随机树高:", np.round(random_heights, 1))

# 属性查看
print("\n--- 数组属性 ---")
print("heights 一维:")
print("  形状 shape:", heights.shape)    # (5,) 表示1维5个元素
print("  数据类型 dtype:", heights.dtype) # float64
print("  元素总数 size:", heights.size)
print("  维度数 ndim:", heights.ndim)

print("dbh_matrix 二维:")
print("  形状 shape:", dbh_matrix.shape)   # (3,2) 表示3行2列
print("  数据类型 dtype:", dbh_matrix.dtype)
print("  元素总数 size:", dbh_matrix.size)
print("  维度数 ndim:", dbh_matrix.ndim)