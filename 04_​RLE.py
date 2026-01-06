def RLE(t):
  sol = []
  n = len(t)
  if n == 0:
    return sol
  elif n == 1:
    sol.append([t[0],1])
    return sol
  else:
    check = t[0]
    count = 1
    for i in range(n-1):
      if t[i+1] != check:
        sol.append([check,count])
        if i == n-2:
          sol.append([t[i+1],1])
        check = t[i+1]
        count = 1
      else:
        count += 1
        if i == n-2:
          sol.append([check,count])
    return sol

t = input()
l = RLE(t)
p = []
for [a,b] in l:
  p.append(a)
  p.append(str(b))
string = ' '.join(p)
print(string)


# exec(input()) # DON'T remove this line