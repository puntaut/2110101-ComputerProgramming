x = input().split(', ')
d = {}
l = []
while len(x) == 2:
  if x[1] not in d:
    d[x[1]] = [x[0]]
    l.append(x[1])
  else:
    if x[0] not in d[x[1]]:
      d[x[1]].append(x[0])
    else:
      pass
  x = input().split(', ')

for key in l:
  y = ', '.join(d[key])
  print(f'{key}: {y}')