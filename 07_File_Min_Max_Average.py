f,year = input().split()
file = open(f, 'r')
students = {}
for line in file:
  sid,score = line.split()
  if sid[0:2:] not in students:
    students[sid[0:2:]] = [float(score)]
  else:
    students[sid[0:2:]].append(float(score))
if year[-2::] in students:
  mx = max(students[year[-2::]])
  mn = min(students[year[-2::]])
  avg = sum(students[year[-2::]])/len(students[year[-2::]])
  print(mn,mx,avg)
else:
  print('No data')
file.close()