dick_list=[30.0,18.0,5.0,0.2,8.5,11.1]

big_dick=0
middle_dick=0
small_dick=0

for dick in dick_list:
    if dick >= 20:
        big_dick += 1
    elif dick >= 10:
        middle_dick += 1
    else:
        small_dick += 1

print(f"总弔数：{len(dick_list)}")
print(f"大弔（≥20 cm）：{big_dick} 根")
print(f"中弔（10-19 cm）：{middle_dick} 根")
print(f"小弔（<10 cm）：{small_dick} 根")