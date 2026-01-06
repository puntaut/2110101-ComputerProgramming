n = int(input())

d = {}
comparison_d = {}

for i in range(n):
  f = input().strip()
  l = input().split()
  s = set(l)
  d[f] = [l,s]

x = input()
while x != '-1':
  for key in d:
    count = 0
    for e in d[key][0]:
      if e == x:
        count += 1
        # print(count)
    comparison_d[key] = (count/len(d[key][0]))*(1/len(d[key][1]))
  # print(comparison_d)
  if max(comparison_d.values()) == 0 and  min(comparison_d.values()) == 0:
    print('NOT FOUND')
  else:
    key = max(comparison_d.keys(), key = lambda k: comparison_d[k])
    print(key)
  x = input()

  # x = input()