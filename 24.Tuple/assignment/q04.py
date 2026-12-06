fruit = ("apple", "mango", "pear")
target = "mango"
for i in fruit:
    if target == i:
        print("true")
        break
else:
    print("false")