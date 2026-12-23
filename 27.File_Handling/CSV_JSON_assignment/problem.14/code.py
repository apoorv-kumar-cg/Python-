import csv,json

first_row=[]     #['name', 'marks']
remaining_row=[]
with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.14/results.json","r",encoding="utf-8") as jsonfile:
    read=json.load(jsonfile)
    for i in read[0]:
        first_row.append(i)
        for j in read:
            val=[]
            for k in j.values():
                val.append(k)
            print(val)               