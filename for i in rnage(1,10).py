
height=[1919,114,514,721]
print("所有树高：")
for i in height:
    print(i,"m")

print("\n带序号显示：")
for idx, h in enumerate(height, start=1):
    print(f"{idx}号树：{h} 米")

total=0
count=0
for i in height:
    total=total+i
    count=count+1
avg=total/count
print(f"\n平均树高：{avg:.2f} 米")

print("\n高于 18 米的树：")
for h in heights:
    if h > 18:
        print(h, "米")