D = [int(e) for e in input().split()]
U = D
D_sort = sorted(D)
def find_p(D_sort):
  n = len(D_sort)
  u = []
  s = 1
  for i in range(0,n):
    s += D_sort[i]
    u.append(s)
  return u
P = find_p(D_sort)

X = []
i = 1
while len(U) > 0:
  ind = (P[i-1] - 1) % len(U)
  xi = U.pop(ind)
  X.append(str(xi))
  i += 1

print(' '.join(X))