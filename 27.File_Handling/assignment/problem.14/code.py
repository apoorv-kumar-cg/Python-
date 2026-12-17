with open("Python-/27.File_Handling/assignment/problem.14/mark.txt","r",encoding="utf-8") as mark:
    with open("Python-/27.File_Handling/assignment/problem.14/result.txt","w",encoding="utf-8") as result:
        for line in mark:
            if not line.strip():
                continue
            name,score=line.split()
            