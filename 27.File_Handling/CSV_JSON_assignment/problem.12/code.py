import csv,json

first_row=[]
remain_row=[]
with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.12/employees.json","r",encoding="utf-8") as jsonfile:
    read=json.load(jsonfile)
    for i in read[0]:
        first_row.append(i)
    for j in read:
        val=[]
        for k in j.values():
            val.append(k)
        remain_row.append(val)




with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.12/employees.csv","w",encoding="utf-8",newline="") as csvfile:
    write=csv.writer(csvfile)
    write.writerow(first_row)
    write.writerows(remain_row)