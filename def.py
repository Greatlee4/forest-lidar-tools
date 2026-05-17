def calc_biomass(dbh, height):
    biomass = 0.1 * (dbh ** 2) * height
    return biomass

tree1_biomass = calc_biomass(20, 15)
tree2_biomass = calc_biomass(25, 18)

print(f"树1 生物量: {tree1_biomass:.2f} kg")
print(f"树2 生物量: {tree2_biomass:.2f} kg")

def calc_volume(dbh, height, form_factor=0.5):
    radius_m = dbh / 200          
    basal_area = 3.1416 * (radius_m ** 2)
    volume = form_factor * basal_area * height
    return volume

# 调用材积计算
v1 = calc_volume(20, 15)
print(f"树1 材积: {v1:.4f} m³")