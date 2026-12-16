# Q-1

# student={
#     "name":"Apoorv",
#     "age":19

# }

# print(student)

# [-----------------------------------------------------------------------]

# Q-2

# student={
#     "name":"Apoorv",
#     "age":19,
#     "city":"Pune"

# }

# print(student["city"])

# [-----------------------------------------------------------------------]

# Q-3

# product={
#     "item":"pen",
#     "price":10
# }

# product["price"]=15

# print(product)

# [-----------------------------------------------------------------------]

# Q-4

# student={
#     "name":"Apoorv",
#     "age":19,
#     "city":"Pune"


# }

# student["course"]="python"

# print(student)

# [-----------------------------------------------------------------------]

# Q-5

# colour={'red': '#f00', 'green': '#0f0', 'blue': '#00f'}

# colour.pop("green")

# print(colour)

# [-----------------------------------------------------------------------]

# Q-6

# mark={'Math': 90, 'Science': 85, 'English': 88} 

# for subject,mark in mark.items():
#     print(subject,mark)

# [-----------------------------------------------------------------------]

# Q-7

# student={'name': 'Arun', 'age': 20}
# print(student.get("city","unknown"))

# [-----------------------------------------------------------------------]

# Q-8

# item={'book': 120, 'pen': 15, 'bag': 500}

# a=0
# for key,num in item.items():
#     a+=num
# print(a)

# [-----------------------------------------------------------------------]

# Q-9

# dic1={'a': 1, 'b': 2}
# dic2={'b': 5, 'c': 3}

# add= dic1|dic2
# print(add)

# [-----------------------------------------------------------------------]

# Q-10

fruit="apple" ,"pear","apple","mango","pear","apple"

dis={}

for i in fruit:
    if i in dis:
        dis[i]+=1
    else:
        dis[i]=1
print(dis)

# [-----------------------------------------------------------------------]

# Q-11

# score={'Asha': 82, 'Ravi': 95, 'Mina': 88}

# high=0
# student=""

# for name,mark in score.items():
#     if mark>high:
#         high=mark
#         student=name

# print(student,high)

# [-----------------------------------------------------------------------]

# Q-12

# score={
#     'Asha': {'Math': 90, 'Science': 85}, 
#     'Ravi': {'Math': 78, 'Science': 92}
#     }

# print(score['Ravi']['Science'])

# [-----------------------------------------------------------------------]

# Q-13

# data1={'Asha': 101, 'Ravi': 102, 'Mina': 103}

# data2={}
# a=""
# b=0
# for name,num in data1.items():
#     data2[num]=name

# print(data2)

# [-----------------------------------------------------------------------]

# Q-14

# menu={'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}

# for item,price in menu.items():
#     if price>=60:
#         print(item)

# [-----------------------------------------------------------------------]

# Q-15

# data={
#     'Sales': ['Asha', 'Ravi'],
#     'Tech': ['Mina', 'Ravi']
#        }

# employee={}

# for dep,name in data.items():
#     for emp in name:
#         if emp not in employee:
#             employee[emp]=[]
#         employee[emp].append(dep)

# # print(employee)

# for i,j in sorted(employee.items()) :
#     print(f"{i} : {" ".join(j)}")
#     # print(" ".join(j))
#     # print(i)

# [-----------------------------------------------------------------------]

# data={
#     'Sales': ['Asha', 'Ravi'],
#     'Tech': ['Mina', 'Ravi']
#        }

# data2={}

# for name,value in data.items():
#     for empolyee in value:
#         if empolyee not in data2:
#             data2[empolyee]=name
#         else:
#             data2[empolyee]+=name


# for i,j in sorted(data.items()):
#     print(f"{i} : {" ".join(j)}")