import random
points=[(random.uniform(0,100),
         random.uniform(0,100),
         round(random.uniform(5,20),2)
           )
    for _ in range(100)]

with open("random_cloud.txt", "w" ) as f:
    for x, y, z in points:
        f.write(f"{x} ,{y}, {z}\n") 
print ("生成完毕")

with open ("random_cloud.txt", "r") as f:
    lines=f.readlines() 
print(f"读取{len(lines)}个点")

