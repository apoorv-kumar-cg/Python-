# # Q-1

# def fn(name,n):
#     if n==1:
#         return name
#     return name + fn(name,n-1)
# print(fn("hello ",3))

# # [------------------------------------------------------------]

# # Q-2

# def fn(n):
#     if n<2:
#         return
    
#     fn(n-1)

#     if n%2==0:
#         print(n) 
        
# print(fn(20))

# # [------------------------------------------------------------]

# # Q-3

# def fn(n):
#     if n<2:
#         return 1

#     fn(n-1)

#     if n%2!=0:
#         print(n)

# print(fn(12))

# # [------------------------------------------------------------]

# # Q-4

# count=0
# def fn(num,digit):
#     global count
#     a=num%10
#     if a==digit:
#         count+=1
#     if num==0:
#         return count
    
#     return fn(num//10,digit)

# print(fn(12312333,3))

# # [------------------------------------------------------------]

# # Q=5

# pro=1
# def fn(n):
#     global pro

#     if n==0:
#         return pro
#     a=n%10
#     pro*=a
#     return fn(n//10)

# print(fn(123))

# # [------------------------------------------------------------]

# # Q-6

# def fn(n):

#     if n<10:
#         return n
#     return fn(n//10)
# print(fn(22111234))

# # [------------------------------------------------------------]

# # # Q-7

# def fn(num,digit):
#     a=num%10
#     if a==digit:
#         return True
#     if num<10:
#         return False
  
#     return fn(num//10,digit)
# print(fn(123,4))


# # [------------------------------------------------------------]

# # Q-8

length=0
def fn(n):
    global length
    length+=1
    if n<10:
        return length
    return fn(n//10)

print(fn(12234534))



# # [------------------------------------------------------------]

# # Q-9

# count=0
# def fn(n,inc):
#     global count
#     inc+=1
#     if n[inc]=="a" or n[inc]=="e" or n[inc]=="i" or n[inc]=="o" or n[inc]=="u":
#         count+=1
#     if len(n)==

# # [------------------------------------------------------------]

# # # Q-10

def fn(text):
    if len(text)==0:
        return ""
    return text[-1]+fn(text[:-1])

print(fn("apoorv"))

# # [------------------------------------------------------------]
