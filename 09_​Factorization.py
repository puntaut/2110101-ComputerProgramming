def factor(N):
  u = N
  factor = []
  k = 2
  while k <= u:
    count = 0
    if u % k == 0:
      while u % k == 0:
        count += 1
        u //= k
      factor.append([k,count])
    k += 1
  return factor

print(factor(2),factor(3))
print(factor(2*3*5*7*11*13*17*19))
print(factor(2**2*3**3*5**5))
print(factor(100151))
print(factor(809*1201))