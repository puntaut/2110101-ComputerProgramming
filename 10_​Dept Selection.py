n = int(input())
d = {}
for i in range(n):
  dept,cap = input().split()
  d[dept] = int(cap)
m = int(input())

student_info = {}

for i in range(m):
  x = input().split()
  sid = x[0]
  score = float(x[1])
  dept_priority = x[2::]
  student_info[score] = (sid,dept_priority)

dept_remain = d

l = [student_info[key] for key in sorted(student_info.keys(), reverse = True)]

result = []

for student in l:
  for dept in student[1]:
    if dept_remain[dept] >= 1:
      result.append((student[0], dept))
      dept_remain[dept] -= 1
      break
    else:
      pass

for sid, dept in sorted(result, key = lambda x: x[0]):
  print(sid, dept)