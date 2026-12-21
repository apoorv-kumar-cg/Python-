import csv

with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.03/employee.csv","a",encoding="utf-8",newline="") as file:
    writer=csv.writer(file)
    writer.writerows([[103, "Amit"]])