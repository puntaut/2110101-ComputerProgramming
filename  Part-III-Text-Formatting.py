fname = input().strip()
k = int(input())
ruler = ''
for i in range(k//10) :
  ruler += '-'*9 + str(i+1) # เพิ่มรอบละ 9 ขีด ตามด้วยตัวเลข
if k % 10 != 0:
  ruler += '-'* (k%10) # เพิ่มที่เหลือ (ถ้ามี)
print(ruler)

s = ''
f = open(fname,'r')
for line in f:
  if line[-1] == '\n':
    s += line[:-1:] + '.'
  else:
    s += line
# print(s)

while s:
  s = s.strip('.')
  if len(s) <= k:
    print(s)
    s = ''
    break
  else:
    if s[k-1] == '.':
      x = s[:k:].rstrip('.')
      if len(x) == 0:
        continue
      print(x)
      s = s[k::]
      continue
    elif s[k] == '.':
      x = s[:k:]
      print(x)
      s = s[k::]
      continue
    elif len(s[:k:].split('.')) == 1:
      pt = s.find('.')
      if pt == -1:
        print(s)
        s = ''
        continue
      x = s[:pt:]
      print(x)
      s = s[pt::]
      continue
    else:
      pt = s.rfind('.',0,k-1)
      x = s[:pt:].strip('.')
      print(x)
      s = s[pt::]
      continue