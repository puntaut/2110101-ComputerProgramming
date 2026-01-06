def missing_digits(t):
  l = []
  u = {str(k): True for k in range(10)}

  for ch in t:
    if ('0' <= ch <= '9'):
      u[ch] = False

  for k in u:
    if u[k]:
      l.append(int(k))
  l.sort()
  return l

exec(input())