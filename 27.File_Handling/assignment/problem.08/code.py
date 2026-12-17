with open("Python-/27.File_Handling/assignment/problem.08/mark.txt","r",encoding="utf-8")as file:
    count=0
    total=0 
    for line in file:
        text=line.strip()
        # print(type(text))
        if text!="":
            mark=int(text)
            # print(type(mark))
            total+=mark
            count+=1

print(f"Total={total}")
print(f"average={total/count}")