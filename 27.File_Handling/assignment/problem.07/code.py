with open("Python-/27.File_Handling/assignment/problem.07/story.txt","r",encoding="utf-8") as file:
    word=file.read().split()
    print(len(word))