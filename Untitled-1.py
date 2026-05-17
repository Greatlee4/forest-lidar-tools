dbh_dict={
    "oak":23.4,
    "pine":28.1,
    "birch":17.5
}
print("原始字典:", dbh_dict)

dbh_dict["maple"]=24.0


dbh_dict["oak"]=25.0
print("new dict",dbh_dict)

oak_dbh=dbh_dict.get("oak")
pine_dbh=dbh_dict.get("pine")
maple_dbh=dbh_dict.get("maple")
print("oak dbh:", oak_dbh)
print("pine dbh:", pine_dbh)
print("maple dbh:", maple_dbh)

ash_dbh=dbh_dict.get("ash","not found")
print("ash dbh:", ash_dbh)

removed_dbh=dbh_dict.pop("birch")
print("removed dbh:", removed_dbh)
print("new dict:", dbh_dict)
print("\n当前林分所有树种及胸径：")
for species, dbh in dbh_dict.items():
    print(f"  {species}: {dbh} cm")

    print(f"树种数量: {len(dbh_dict)}")

avg_dbh=sum(dbh_dict.values())/len(dbh_dict)
print(f"平均胸径: {avg_dbh:.2f} cm")    

trees={"oak":[23.4,24.1,22.8],"pine":[28.1,29,5]}
print("oak:", trees["oak"])
new_oak_heights=[h+1 for h in trees["oak"]]
print("增加 1 米后:", new_oak_heights)
