x1 =  float(input('Enter x1: '))
x2 =  float(input('Enter x2: '))
y1 =  float(input('Enter y1: '))
y2 =  float(input('Enter y2: '))


def distance(x1, y1, x2, y2):
    return (((x1-x2)**2) +((y1-y2)**2))**(1/2)

def midpoint(x1,y1,x2,y2)-> tuple[float, float]:
    return (x1+x2)/2, (y1+y2)/2

print(f'{distance(x1,y1,x2,y2):.3f}')