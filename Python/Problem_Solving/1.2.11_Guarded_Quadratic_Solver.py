def solve_quadratic(a,b,c):#-> tuple[float,float]:
    return (-b+(b**2-4*a*c)**(1/2))/(2*a), (-b-(b**2-4*a*c)**(1/2))/(2*a)

a, b = solve_quadratic(2,3,4)
print(a, b)