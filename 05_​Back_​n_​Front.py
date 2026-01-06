n = 0
l = []
first_sect_n = int(input())
for i in range(first_sect_n):
  input1 = int(input())
  if n % 2 == 0:
    l.append(input1)
    n += 1
  else:
    l.insert(0,input1)
    n -=1

input2 = [int(e) for e in input().split()]
for e in input2:
  if n % 2 == 0:
    l.append(e)
    n += 1
  else:
    l.insert(0,e)
    n -= 1

while True:
  input3 = int(input())
  if input3 == -1:
    break
  elif n % 2 == 0:
    l.append(input3)
    n += 1
  elif n % 2 == 1:
    l.insert(0,input3)
    n -= 1
print(l)
