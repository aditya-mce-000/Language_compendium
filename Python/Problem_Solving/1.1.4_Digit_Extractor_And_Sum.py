def sum_and_reversed_int(num: int)-> tuple[int, int]:
    dig_1 = num % 10
    num = num//10
    dig_10 = num % 10
    num = num//10
    dig_100 = num % 10
    num = num//10
    dig_1000 = num % 10
    Reverse = dig_1*1000 + dig_10*100 + dig_100*10 + dig_1000
    Sum = dig_1 + dig_10 + dig_100 + dig_1000 
    return Sum, Reverse

try:
    num = int(input('Enter a 4-digit positive number: '))
    Sum, Reverse = sum_and_reversed_int(num)
    print(f'Sum: {Sum} and Reversed Integer: {Reverse}')
except:
    print(f'Invalid Input')