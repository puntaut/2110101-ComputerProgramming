x = int(input())
if x > 0:
  print('positive')
  if x % 2 == 0:
    print('even')
  else:
    print('odd')
elif x < 0:
  print('negative')
  if x % 2 == 0:
    print('even')
  else:
    print('odd')
else:
  print('zero')
  print('even')