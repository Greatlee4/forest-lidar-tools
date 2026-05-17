def add_one(x):
    return x + 1


add_one_lambda = lambda x: x + 1

print(add_one(10), add_one_lambda(10))  # 11 11

heights_ground = [12.5, 16.8, 14.2, 18.1]   # 地面到树梢高

# 使用 lambda 和 map 将每个高度加 1.3
heights_adjusted = list(map(lambda h: h + 1.3, heights_ground))
print("原高度:", heights_ground)
print("加1.3后:", heights_adjusted)