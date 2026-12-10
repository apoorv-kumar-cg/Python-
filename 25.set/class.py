# app={1,2,3,4,5,6,7,8,9}

# app.remove(1)
# print(app)

# app.discard(9)
# print(app)

# app.discard(99)
# print(app)

# print(app.pop())
# print(app)

# app.clear()
# print(app)

# set1={1,2,3,12,2,3,("qq","ww","ee"),True,False,"hi","hello","hi"}
# print(set1)


import math

def is_prime(n: int) -> bool:
    """Returns True if n is a prime number, otherwise False."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    
    # Check divisors up to the square root of n
    limit = math.isqrt(n)
    for i in range(5, limit + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False
            
    return True

# Example usage
number = 29
if is_prime(number):
    print(f"{number} is a prime number.")
else:
    print(f"{number} is not a prime number.")