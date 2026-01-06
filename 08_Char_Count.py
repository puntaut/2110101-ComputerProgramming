d = {}
a = [e for e in input().lower() if 'a' <= e <= 'z' ]
for s in a:
  if s not in d:
    d[s] = 1
  else:
    d[s] += 1
l = [[-d[k], k] for k in d]
l.sort()
for a,b in l:
  print(b, '->', -a)
