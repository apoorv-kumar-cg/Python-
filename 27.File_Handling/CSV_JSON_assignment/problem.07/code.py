import csv

with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.07/students.csv", "r", newline="", encoding="utf-8") as student: 
    with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.07/passed.csv", "w", newline="", encoding="utf-8") as passed:
        reader = csv.DictReader(student)
        writer = csv.DictWriter(passed, fieldnames=["name", "marks"])

        writer.writeheader()
        for row in reader:
                if int(row["marks"]) >= 40:
                    writer.writerow(row)