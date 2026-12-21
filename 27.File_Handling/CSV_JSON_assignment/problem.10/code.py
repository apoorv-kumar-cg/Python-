import json

id=int(input("Enter id:-"))
quantity=int(input("Enter Quantity:-"))

with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.10/inventory.json","r",encoding="utf-8")as file :
    product=json.load(file)

found=False
for item in product:
    if item["id"]==id:                                   
        item["quantity"]=quantity
        found=True
        break

if found:
    with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.10/inventory.json","w",encoding="utf-8") as file:
        json.dump(product,file,indent=4)
else:
    print("Product not found")




