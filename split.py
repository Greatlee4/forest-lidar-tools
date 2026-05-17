raw_input=input("请输入多个胸径，用空格隔开：")

dbh_strings=raw_input.split()
dbh_list=[float(dbh) for dbh in dbh_strings]

big=sum(1 for dbh in dbh_list if dbh >=30)
middle=sum(1 for dbh in dbh_list if  15<= dbh <30)
small=sum(1 for dbh in dbh_list if dbh <15)

print("胸径大于30的:%d"%big)
print("胸径15-30的:%d"%middle)
print("胸径小于15的:%d"%small)