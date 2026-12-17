
search = input("enter your word:- ").strip().lower()
count = 0

with open("Python-/27.File_Handling/assignment/problem.13/message.txt", "r", encoding="utf-8") as file:
    for line in file:
        for word in line.lower().split():
            if word == search:
                count += 1

print(count)