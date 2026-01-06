n = int(input())
student_info = set()
groups = set()
class_ofs = set()
depts = set()
filter_info = [groups, class_ofs, depts]
for i in range(n):
  t = tuple(input().split())
  for i,e in enumerate(list(t)[1::]):
    if e not in filter_info[i]:
      filter_info[i].add(e)
    else:
      pass
  student_info.add(t)

fltr = input().split()

u = student_info

if len(fltr) == 0:
  if len(u) == 0:
    print('Not Found')
  else:
    result = sorted(u, key = lambda x: x[0])
    for e in result:
      print(' '.join(list(result)))
else:
  for f in fltr:
    if f in filter_info[1]:
      selected = set()
      for e in u:
        if f == e[2]:
          selected.add(e)
      u = u & selected
    elif f in filter_info[2]:
      selected = set()
      for e in u:
        if f == e[3]:
          selected.add(e)
      u = u & selected
    elif f in filter_info[0]:
      selected = set()
      for e in u:
        if f == e[1]:
          selected.add(e)
      u = u & selected
    else:
      u = set()
  result = sorted(u, key = lambda x: x[0])
  if len(u) == 0:
    print('Not Found')
  else:
    for e in result:
      print(' '.join(list(e)))

