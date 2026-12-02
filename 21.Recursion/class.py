# def show(n):
#     if n == 0:
#         print("End")
#         return

#     print("Start", n)
#     show(n - 1)
#     print("Back", n)

# show(2)

# [------------------------------------------------------------]

count=0
def fn(n,count):
    if n==count:
        return
    count+=1
    print(count)
    fn(n,count)

fn(4,count)

# [------------------------------------------------------------]
