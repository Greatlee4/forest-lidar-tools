raw_data="18.8, 15.8, 15.4; 15.5, 16.2, 17.5; 19.2, 10.2, 8.5"

points=raw_data.split(";")
print("分割后的结果：",points)

print("解析结果")
for i ,point_str in enumerate(points,start=1):
    point_str=point_str.strip()
    point=point_str.split(",")
    x,y,z=map(float,point)
    print("点{}: x={},y={},z={}".format(i,x,y,z))