with open("Python-/27.File_Handling/assignment/problem.12/raw.txt","r",encoding="utf=8") as raw:
    with open("Python-/27.File_Handling/assignment/problem.12/clean.txt","w",encoding="utf-8") as clean:
        line=raw.readlines()
        for i in line:
            if i.strip():
                clean.write(i)