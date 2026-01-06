import math

a = float(input())
b = float(input())
c = float(input())

x1 = round((-b-math.sqrt((b**2)-(4*a*c)))/(2*a),3)
x2 = round((-b+math.sqrt((b**2)-(4*a*c)))/(2*a),3)


print(f'{x1} {x2}')