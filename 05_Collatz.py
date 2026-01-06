n = int(input())
l = []
while n != 1:
  l.append(str(n))
  if n % 2 == 0:
    n //= 2
  else:
    n = 3*n + 1
l.append(str(n))

out = '->'.join(l[-15::])
print(out)