# Practice problem

# Q=1

def a():
    city="gaya"
    print(city)
a()

# [-----------------------------------------------------]

# Q-2
school="Dav"
def call():
    global school
    print(school)
call()

# [-----------------------------------------------------]

# Q-3
apoorv=True
if apoorv==True:
    weather="sunny"
print(weather)

# [-----------------------------------------------------]

# Q-4

for i in range(0,2):
    weather="Sunny as well as cloudy"
    
print(weather)

# [-----------------------------------------------------]

# Q-5

answer="Scope is where a variable can be accessed in your code. Lifetime is how long it stays in memory during execution."

# [-----------------------------------------------------]

# Q-6

test=200
value=100

# [-----------------------------------------------------]

# Q-7

clicks = 0
def click():
    global clicks
    clicks += 1
    print(clicks)
click()

# [-----------------------------------------------------]
# Q-8
ans="because in function we print name before decleare and also not we do not call globle scope" 

# [-----------------------------------------------------]

# Q-9

def a():
    num=10
    def b():
        nonlocal num
        num+=10
        print(num)
    b()
a()

# [-----------------------------------------------------]

# Q-10

def fruits():
    return ["Mango", "Banana", "Guava"]

OG_fruits = fruits()
print("Original list:", OG_fruits)

OG_fruits.append("Papaya")
OG_fruits[0] = "Pomegranate"

print("My list:", OG_fruits)

# [-----------------------------------------------------]

# Q-11

count = 0
def increment():
    global count
    count += 1
    return count
print(increment())
print(increment())
print(increment())


# [-----------------------------------------------------]

# Q-12

x=1
def outer():
    x=2
    def inner():
        x=3
        print(x)
    inner()
    print(x)
outer()
print(x)

# [-----------------------------------------------------]

# Q-13

# for loop does not have its own scope, so the variable sticks around after it finishes. A list comprehension has an isolated scope, so the variable stays trapped inside and won't overwrite

# [-----------------------------------------------------]

# Q-14

# a function returns an inner function, that inner one "remembers" its original outer variables. This keeps those variables alive in memory even after the main function has finished

# [-----------------------------------------------------]

# Q-15

# a variable list or sum overwrites Python's actual built-in tools. If you try to use the real list() function later in your script, your code will crash

# [-----------------------------------------------------]
