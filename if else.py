dbh_input=input("请输入文本：")
dbh_input=float(dbh_input)

if dbh_input>=7999:
   grade= ("超大杯")
elif dbh_input>=5999:
   grade= ("大杯")
elif dbh_input>=3999:
   grade= ("中杯")
elif dbh_input>799:
   grade= ("小杯")
else:
   grade= ("提丰")   

print(f"DPS{dbh_input}?{grade}!")   

