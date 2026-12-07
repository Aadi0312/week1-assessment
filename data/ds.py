import csv
data=[
["department","head","budget"],
["Sales","Vikram",500000],
["HR","Sneha",300000],
["IT","Rohan",1200000],
["Finance","Kavita",800000],
["Legal","Arjun",250000]]
with open("departments.csv","w",newline="") as file:
    writer=csv.writer(file)
    writer.writerows(data)