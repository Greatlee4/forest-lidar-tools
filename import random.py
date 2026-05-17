import random
def generate_dps_data(n=10):
    data=[]
    for _ in range(n):
        dps = round(random.uniform(1000, 5000))
        data.append(dps)
    return data
print(generate_dps_data())

for dps in generate_dps_data():
    if dps > 3000:
        greet=("High DPS")
    elif dps > 2000:
        greet=("Medium DPS")
    else:
        greet=("Low DPS")

print(f"dps={dps}, {greet}")