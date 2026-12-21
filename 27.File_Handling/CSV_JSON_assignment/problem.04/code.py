import json

with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.04/student.json","r",encoding="utf-8",newline="") as file:
    student = json.load(file)

print(f"Name: {student["name"]}")
print(f"Age: {student["age"]}")
print(f"Course: {student["course"]}")