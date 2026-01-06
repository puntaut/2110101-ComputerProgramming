import math

n = float(input())
lower = (math.sqrt(2*math.pi))*(n**(n+(0.5)))*(math.e**(-n+(1/((12*n)+1))))
upper = (math.sqrt(2*math.pi))*(n**(n+(0.5)))*(math.e**(-n+(1/(12*n))))

print(lower)
print(upper)