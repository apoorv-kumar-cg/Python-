# Q-1

# add=0
# count=1
# def fn(n,count):
#     global add
#     count+=1
#     if n==0:
#         return add
#     if count%2==0:
#         a=n%10
#         add+=a
#     return fn(n//10,count)
# print(fn(1234567,count))



# def func(n):
#     if n < 10:
#         return 0
#     n = n // 10
#     return n%10 + func(n//10)
# print(func(1234567))

# [-------------------------------------------------------------------] 

# Q-2

# def fn(text):
#     if len(text)==0:
#         return ""
#     return text[-1]+fn(text[:-1])

# print(fn("1234"))

# [-------------------------------------------------------------------] 

# Q-3

# def fn(word,i,j):
#     if i<j:
#         if str[i]!=str[j]:
#             return "not palinddrom"
#         else:
#             return "palinddrom"
#     i+=1
#     j+=1
#     return fn(word,i,j)
# str="skdjuj"
# print(fn(str,0,len(str)-1))




# [-------------------------------------------------------------------]

# Q-4

# def fn(text,char):
#     if not text:
#        return 0
#     if text[0]==char:
#        return 1+fn(text[1:],char)
#     else:
#        return fn(text[1:],char)

# print(fn("ggggg", "g"))

# [-------------------------------------------------------------------]

# Q-5

# def fn(a,b):
#     if b==0:
#         return a
#     return fn(b,a%b)
# print(fn(48,18))

# [-------------------------------------------------------------------]

# Q-6

# def fn(n):
#     if n==0:
#        return "error"
#     if n==1:
#         return "Nor prime nor composit"
#     if n==2:
#         return "prime number"
    
    

# [-------------------------------------------------------------------]

# Q-7

# choice=""
# def fn(text,n):
#     global choice
#     if text[0]==n:
#         return fn(text[1:],n)
#     else:
#         return text[0]+fn(text[1:],n)

# print(fn("mississippi", "s"))

# [-------------------------------------------------------------------]

# Q-8

# choice=""

# def fn(n):
#     global choice
#     if n==0:
#         return "0"
#     if n==1:
#         choice+="1"
#         return choice
#     a=n%2
#     a=str(a)
#     choice+=a
#     return fn(n/2)

# print(fn(13))



    
# [-------------------------------------------------------------------]

# Q-9

# def fn(n):
#     if n=="":
#         return "NOT VALID"
    

# [-------------------------------------------------------------------]

# Q-10



# [-------------------------------------------------------------------]
