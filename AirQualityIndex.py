pm25 = [int(e) for e in input().split()]
n = len(pm25)

aqi1 = '..|+........'
aqi2 = '..|..+......'
aqi3 = '..|....+....'
aqi4 = '..|......+..'
aqi5 = '..|........+'

print('AQI|1 2 3 4 5')
print('-'*13)
for i,e in enumerate(pm25):
  if e < 25:
    print(f'{i+1}{aqi1}')
  elif 25 <= e < 50:
    print(f'{i+1}{aqi2}')
  elif 50 <= e < 100:
    print(f'{i+1}{aqi3}')
  elif 100 <= e < 200:
    print(f'{i+1}{aqi4}')
  else:
    print(f'{i+1}{aqi5}')
print('-'*13)