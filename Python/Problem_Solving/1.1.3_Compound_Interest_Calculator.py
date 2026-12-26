# P = float(input('Principal: Rs '))
# R = float(input('Annual Rate: '))
# n = float(input('Compounding Frequency: '))
# t = float(input('Years: '))
# A = P*((1+R/(100*n))**(n*t))# expo operator
# I = A - P

# print(f'Amount = {A:.2f}, Net Interest = {I:.2f}')

# Cleaner Version

def compound_interest(principal: float, annual_rate: float, freq: int, years: float) -> tuple[float, float]:
    if principal < 0 or years < 0 or freq <= 0:
        raise ValueError('Principal and years must be >= 0; frequency must be > 0.')

    amount = principal * ((1+annual_rate/(100*freq))**(freq*years))
    interest = amount - principal
    return amount, interest

try:
    P = float(input('Principal: Rs '))
    R = float(input('Annual Rate: '))
    n = int(input('Compounding Frequency: '))
    t = float(input('Years: '))

    A, I = compound_interest(P,R, n, t)
    print(f'Amount = {A:.2f}, Net Interest = {I:.2f}')
except ValueError as err:
    print(f'Invalid input: {err}')