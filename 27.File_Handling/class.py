# file=open("Python-/27.File_Handling/data.txt","r",encoding="utf-8")

# print(file.read())

# print(file.read(10))

# print(file.readline())

# print(file.readlines())

# print(repr(file.readline()))
# print(repr(file.readline()))
# print(repr(file.readline()))
# print(repr(file.readline()))

# total=0
# count=0
# for l in file:
#     text = l.strip()
#     if text != "":
#         marks = int(text)
#         total += marks
#         count += 1
# file.close()
# print("Total:", total)
# if count > 0:
#     print("Average:", total / count)
# else:
#     print("No marks available")

# [========================================================================]

# with open("Python-/27.File_Handling/data.txt","r",encoding="utf-8") as data:

#     total=0
#     for i in data.read().split():
#         # print(i)
#         for j in i[1:-2]:
#             # print(j)
#             if j !=",":
#                 total+=int(j)
#                 # print(total)
#     print(total)


# [========================================================================]

# num=int(input("Enter:-"))
# count=0
# for i in range(2,num+1):
#     if num%i==0:
#         count+=1
# if count==1:
#     print(True)
# else:
#     print(False)

# [========================================================================]

# import json

# with open("Python-/27.File_Handling/student.json","r",encoding="utf-8") as file:
#     student=json.load(file)


# print(student["user"])
# print(student["marks"][1])
# print(student["passed"])

# import json

# students={"name":"apoorv","mark":10,"pass":True}

# with open("Python-/27.File_Handling/student.json","w",encoding="utf-8") as file:
#     json.dump(students, file, indent=4, ensure_ascii=False)

# [========================================================================]

# import csv
# with open("Python-/27.File_Handling/data.csv","r",encoding="utf-8",newline="") as file:
#     reader=csv.reader(file)
#     for row in reader:
#         print(row)
#     # print(reader)

# [========================================================================]

# import csv
# with open("Python-/27.File_Handling/data.csv","w",encoding="utf-8",newline="") as file:
#     write=csv.writer(file)
#     write.writerows([["name","marks"],["apoorv",90],["arpit",100]])

# [========================================================================]

import csv
with open("Python-/27.File_Handling/data.csv","r",encoding="utf-8",newline="") as  file:
    read=csv.DictReader(file)
    for i in read:
        print(i)
