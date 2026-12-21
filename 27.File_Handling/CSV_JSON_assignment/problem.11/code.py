import csv
import json

student=[]

with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.11/students.csv","r",encoding="utf-8",newline="") as csvfile:
    read=csv.DictReader(csvfile)
    for i in read:
        # print(i)
        student.append({
            "name":i["name"],"marks":int(i["marks"])
        })

with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.11/students.json","w",encoding="utf-8") as jsonfile:
    json.dump(student,jsonfile,indent=4)