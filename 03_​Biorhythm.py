normalyear = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
leapyear = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
import math

def isleapyear(y):
  if ((y % 4 == 0) and (y % 100 != 0)) or (y % 400 == 0):
    return True
  else:
    return False

def calendardisplacement(d1,m1,y1,d2,m2,y2):
  ds = 0
  n_y1 = y1-543
  n_y2 = y2-543
  if n_y1 == n_y2:
    if m1 == m2:
      return (d2-d1)
    else:
      for m in range(m1+1,m2):
        if isleapyear(n_y1):
          ds += leapyear[m-1]
        else:
          ds += normalyear[m-1]
      ds += d2-1
      if isleapyear(n_y1):
        ds += leapyear[m1-1]-(d1-1)
        return ds
      else:
        ds += normalyear[m1-1]-(d1-1)
        return ds
  else:
    for y in range(n_y1+1,n_y2):
      # ds += 365
      if isleapyear(y):
        ds += 366
      else:
        ds += 365
    for m in range(12,m1,-1):
      if isleapyear(n_y1):
        ds += leapyear[m-1]
      else:
        ds += normalyear[m-1]
    for m in range(1,m2):
      if isleapyear(n_y2):
        ds += leapyear[m-1]
      else:
        ds += normalyear[m-1]
    ds += d2-1
    if isleapyear(n_y1):
      ds += leapyear[m1-1]-(d1-1)
      return ds
    else:
      ds += normalyear[m1-1]-(d1-1)
      return ds

d1,m1,y1,d2,m2,y2 = [int(e) for e in input().split()]
t = calendardisplacement(d1,m1,y1,d2,m2,y2)
physical = math.sin((2*math.pi*t)/23)
emotional = math.sin((2*math.pi*t)/28)
intellectual = math.sin((2*math.pi*t)/33)
print(f'{t} {physical:.2f} {emotional:.2f} {intellectual:.2f}')