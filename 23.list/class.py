# num=[12,4,34,34,34,5,6,7,8,9,10, 10, 20, 30,3, 1, 2]

# num.pop()
# print(num.pop())
# print(num)

# num.pop(1)
# print(num)


# num.insert(4,90)
# print(num)

# # num.insert(5,[70,50])
# print(num)

# num.extend([20,30])
# print(num)

# # num.append([100,200])
# print(num)

# num.remove(5)
# print(num)

# a=num.index(34)
# print(a)

# b=num.count(34)
# print(b)

# num.sort()
# print(num)

# num.reverse()
# print(num)

# del num[0:]
# print(num)

# num.clear()
# print(num)

# [-----------------------------------------------------------------------]

# import copy

# num=[12,34,5,6,[20,30],7,8,9]
# number=num.copy()

# number[2]=50
# number[4][1]=300

# print(num)
# print(number)

# [-----------------------------------------------------------------------]

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row in range(len(matrix)):
    for value in range(len(matrix[row])):
        print(matrix[value][row], end=" ")
    print()

# [-----------------------------------------------------------------------]

# making matrix

# row=int(input("enter no of row:-"))
# col=int(input("enter no of colomn:-"))
# matrix=[]

# for i in range(row):                    
#     lst=[]
#     for j in range(col):
#         items=int(input(f"Enter the items for {i,j}"))
#         lst.append(items)
#     matrix.append(lst)

# for i in range(row):
#     for j in range(col):
#         print(matrix[i][j], end=" ")
#     print()


# [---------------------------------------------------------]

