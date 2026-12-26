def double(n: float):
    return n*2

def square(n: float):
    return n**2

def increment(n: float):
    return n + 1

def apply_twice(func, value: float):
    return func(func(value))

print(apply_twice(double, 12))