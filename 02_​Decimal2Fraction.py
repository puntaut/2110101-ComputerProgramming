import math

d = input().split(",") # list 3 ตัว
a0 = d[0]
a1 = d[1]
a2 = d[2]
a1a2 = a1 + a2
a = int(a1a2) - int("0"+a1)
b = int("9"*len(a2) + "0"*len(a1))
r = math.gcd(a,b)
b2 = (b//r)
x = (((b * int(a0)) + a)//r)
y = b2

print(x, "/", y)