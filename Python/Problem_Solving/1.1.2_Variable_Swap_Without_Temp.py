# Method 1 
a = 9
b = 8
a = a + b # a_old+b_old
b = a - b # a_old
a = a - b # b_old
print(a, b)

# Method 2
def swap(a,b)->tuple[int, int]:
    return b, a

a = 9
b = 8
a,b = swap(a,b)
print(a, b)