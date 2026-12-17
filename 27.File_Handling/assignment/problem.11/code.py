with open("Python-/27.File_Handling/assignment/problem.11/number.txt","r",encoding="utf-8") as file:
    num=file.readlines()
    number=[]
    for i in num:
        if i.strip()!="":
            number.append(int(i))


with open("Python-/27.File_Handling/assignment/problem.11/even.txt","w",encoding="utf-8") as even:
    with open("Python-/27.File_Handling/assignment/problem.11/odd.txt","w",encoding="utf-8") as odd:
        for i in number:
            if i%2==0:
                even.write(str(i)+"\n")
            else:
                odd.write(str(i)+"\n")
