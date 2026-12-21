import csv

with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.01/student.csv","r",encoding="utf-8",newline="")as file:
    reader=csv.DictReader(file)
    for row in reader:
        print(row["name"],row["marks"])