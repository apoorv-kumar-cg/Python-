import csv

with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.02/products.csv","w",encoding="utf-8",newline="") as file:
    write=csv.writer(file)
    write.writerow(["name","price"])
    write.writerows([["Pen", 10], ["Notebook", 50], ["Pencil", 5]])