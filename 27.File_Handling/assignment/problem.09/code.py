with open("Python-/27.File_Handling/assignment/problem.09/source.txt","r",encoding="utf-8") as file:
    line=file.read()
    print(line)

    with open("Python-/27.File_Handling/assignment/problem.09/destination.txt","w",encoding="utf=8") as file:
        file.write(line)