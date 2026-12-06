a ={1,2,3,4}
b={2,3,5}
c={3,4,6}
d=a&b
e=b&c
g=c&a
f=(d|e|g)-(a&b&c)
print(f)