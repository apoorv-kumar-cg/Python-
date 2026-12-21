import csv

total = 0
count = 0

with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.06/mark.csv", mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        total += int(row["marks"])
        count += 1

if count == 0:
    print("No records found")
else:
    average = total / count
    print(f"Total: {total}")
    print(f"Average: {average:.2f}")