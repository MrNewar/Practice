# bill = int(input("enter your subtotal bill: "))
# no_of_friends = int(input("enter no of friends: "))
# bill += 0.2 * bill #bill after tax = bill + 20% of bill
# print(f"Each friends has to pay {round((bill/no_of_friends),2)}") #round lekhera tyo 2 ley chaii pachadi kati ota decimal dekhauni vneara ho like 2 xa vaney 2 ota 




import csv
import json
 
output = []

with open("employ.csv","r")as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row["department"].strip().lower() == "computer":
            output.append({
                "name": row["name"],
                "salary": row["salary"]
            })

with open("summary.json","w") as f:
    json.dump(output,f,indent=4)
