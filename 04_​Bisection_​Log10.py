a = float(input())
import math
x = a
l = 0

while x >= 10:
  x //= 10
  l += 1
u = l+1

while not math.isclose(a,10**((u+l)/2)):
  if a < 10**((u+l)/2):
    u = ((u+l)/2)
  else:
    l = ((u+l)/2)
print(round((u+l)/2,6))