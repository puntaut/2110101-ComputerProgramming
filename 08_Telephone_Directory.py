dname = {}
dnum = {}
ans = []
n = int(input())
for i in range(n):
  name1,name2,num = input().split()
  name = name1 + ' ' + name2
  dname[name] = num
  dnum[num] = name

m = int(input())
for i in range(m):
  x = input()
  if x in dname:
    ans.append(x + ' --> ' + dname[x])
  elif x in dnum:
    ans.append(x + ' --> ' + dnum[x])
  else:
    ans.append(x + ' --> ' + 'Not found')
for s in ans:
  print(s)