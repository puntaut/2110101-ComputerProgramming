import math as m

n = int(input())
l = []
for i in range(n):
  x,y = [float(e) for e in input().split()]
  num = i+1
  d = m.sqrt(x**2+y**2)
  l.append([d,num,(x,y)])
l.sort()

print(f'#{l[2][1]}: {l[2][2]}')
# print(l)