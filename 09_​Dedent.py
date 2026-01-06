n = int(input())
l = []
for i in range(n):

  x = input()
  count = 0
  for ch in x:
    if ch == '.':
      count += 1
    else:
      break
  s = (count//2)*'.' + x[count::]
  l.append(s)
print('\n'.join(l))