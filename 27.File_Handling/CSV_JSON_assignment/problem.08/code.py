import csv
search=input("enter:- ").lower()

with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.08/products.csv","r",encoding="utf-8") as file:
    read=csv.DictReader(file)
    for row in read:
        if row["name"].lower()==search:
            print(f"{row["name"]}:{row["price"]}")