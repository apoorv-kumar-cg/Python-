import json,csv
summary={}

with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.13/employees.csv","r",encoding="utf-8") as csvfile:
    read=csv.DictReader(csvfile)
    for i in read:
        dept=i["department"]
        salary=int(i["salary"])

        if dept not in summary:
            summary[dept]={"count":0,"total_salary":0}

        summary[dept]["count"]+=1
        summary[dept]["total_salary"]+=salary

with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.13/summary.json","w",encoding="utf-8") as jsonfile:
    json.dump(summary,jsonfile,indent=4)