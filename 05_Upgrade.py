grade = ['F', 'D', 'D+', 'C', 'C+', 'B', 'B+', 'A']
l = []
ids = []
grades = []
n = 0

while True:
  i = input()
  if i == 'q':
    break
  ids.append(i.split()[0])
  grades.append(i.split()[1])
  n += 1
# print(grades)
uids = input().split()
for e in uids:
  if e in ids:
    i = (ids.index(e))
    current_grade = grades[i]
    if current_grade != 'A':
      grades[i] = grade[grade.index(current_grade)+1]
# print(grades)

for i in range(n):
  print(ids[i], grades[i])