# # section=A

# # Q-1
# ans="2" \
#     "1" \
#     "stop" \
#     "1" \
#     "2"


# # [------------------------------------------------------------]

# # Q-2

# def total(n):
#     if n == 0:
#         return 0

#     return n + total(n - 1)
# print(total(4))

# # [------------------------------------------------------------]

# # Q-3

# def count(n):
#     if n == 0:
#         print("End")
#         return

#     count(n - 1)

# count(2)

# # [------------------------------------------------------------]
# # Q-4

# def answer(n):
#     if n == 0:
#         return "end"

#     return n + answer(n - 1)

# answer(3)

# # [------------------------------------------------------------]

# # Q-5

# def fn(n):
#     if n==0:
#         print("Done")
#         return
#     print(n)
#     fn(n-1)

# fn(3)

# # [------------------------------------------------------------]

# # Q-6
        
# def fn(n):
#     if n==0:
#         return
#     fn(n-1)
#     print(n)
# fn(4)

# fn(4)

# # [------------------------------------------------------------]

# # Q-7

# def fn(n):
#     if n==0:
#         return 0
#     return n+fn(n - 1)

# print(fn(3))

# [------------------------------------------------------------]

# Q-8

# def fn(n):
#     if n==0:
#         return 1
#     return n*fn(n-1)

# print(fn(3))

# [------------------------------------------------------------]

# Q-9

# sum=0
# def fn(n):
#     global sum
#     a=n%10
#     sum+=a
#     if n==0:
#         return 0
#     fn(n//10)
#     return sum

# print(fn(7))

# [------------------------------------------------------------]

# Q-10

def fn(base,expo):
    if expo ==0:
        return 1
    return base*fn(base,expo-1)
print(fn(12,2))

# [------------------------------------------------------------]

# Q-11

count=0
def fn(n):
    global count
    count+=1
    if n<10:
        return count
    fn(n//10)
    return count
    

print(fn(12345))

# [------------------------------------------------------------]

# Q-12

# def fn(text):
    # if len(text)==0:
        # return ""
    # return text[-1]+fn(text[:-1])
# 
# print(fn("apoorv"))
# 
# [------------------------------------------------------------]

# Q-13

# def fn(n):
#     if n==0:
#         return 0
#     if n==1:
#        return 1
#     return fn(n-1)+fn(n-2)


# [------------------------------------------------------------]

# Q-14

# def fn(n):
    # if n<10:
        # return n
    # last=n%10
    # rest=fn(n//10)
# 
    # if last>rest:
        # return last
    # else:
        # return rest
    #   
# print(fn(1987))
# 
# [------------------------------------------------------------]

# Q-15

# def mystery(n):
#     if n <= 1:
#         return n

#     return mystery(n - 1) + mystery(n - 2)
# print(mystery(4))

# [------------------------------------------------------------]

# Q-16

# def factorial(n):
#     if n == 0:
#         return 1
#     return n * factorial(n - 1)
# print(factorial(4))

# [------------------------------------------------------------]

# Q_17

# def stop_at_zero(n):
#     if n == 0:
#         return

#     return stop_at_zero(n)

# print(stop_at_zero(5))

