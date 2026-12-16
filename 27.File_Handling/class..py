# file=open("Python-/27.File_Handling/data.txt","r",encoding="utf-8")

# print(file.read())

# print(file.read(10))

# print(file.readline())

# print(file.readlines())

# print(repr(file.readline()))
# print(repr(file.readline()))
# print(repr(file.readline()))
# print(repr(file.readline()))

# total=0
# count=0
# for l in file:
#     text = l.strip()
#     if text != "":
#         marks = int(text)
#         total += marks
#         count += 1
# file.close()
# print("Total:", total)
# if count > 0:
#     print("Average:", total / count)
# else:
#     print("No marks available")

# [========================================================================]

# with open("Python-/27.File_Handling/data.txt","r",encoding="utf-8") as data:

#     total=0
#     for i in data.read().split():
#         # print(i)
#         for j in i[1:-2]:
#             # print(j)
#             if j !=",":
#                 total+=int(j)
#                 # print(total)
#     print(total)


# [========================================================================]
num=int(input("Enter:-"))
count=0
for i in range(2,num+1):
    if num%i==0:
        count+=1
if count==1:
    print(True)
else:
    print(False)