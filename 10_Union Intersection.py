n = int(input())
listofset = []
for i in range(n):
  s = {e for e in input().split()} 
  listofset.append(s)
if len(listofset) == 0:
  print('0\n0')
else:
  print(len(set.union(*listofset)))
  print(len(set.intersection(*listofset)))