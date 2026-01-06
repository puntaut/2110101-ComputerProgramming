t = input()
count = 0
s = 0
while t != 'q':
  s += float(t)
  count += 1
  t = input()
if count == 0:
  print('No Data')
else:
  print(round(s/count,2))