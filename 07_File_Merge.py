f1,f2 = input().split()
file1 = open(f1, 'r', encoding='utf-8')
file2 = open(f2, 'r', encoding='utf-8')

line1 = file1.readline().split()
line2 = file2.readline().split()

def is_same_faculty(sid1,sid2):
  if sid1[-2::] == sid2[-2::]:
    return True
  else:
    return False

def is_lower_faculty(sid1,sid2):
  if int(sid1[-2::]) < int(sid2[-2::]):
    return True
  else:
    return False

def is_lower_sid(sid1,sid2):
  if int(sid1[:-2:]) < int(sid2[:-2:]):
    return True
  else:
    return False

while not (len(line1) == 0 and len(line2) == 0):
  if len(line1) == 2 and len(line2) == 2:
    sid1,grade1 = line1
    sid2,grade2 = line2
    if is_same_faculty(sid1,sid2):
      if is_lower_sid(sid1,sid2):
        print(sid1,grade1)
        line1 = file1.readline().split()
      else:
        print(sid2,grade2)
        line2 = file2.readline().split()
    else:
      if is_lower_faculty(sid1,sid2):
        print(sid1,grade1)
        line1 = file1.readline().split()
      else:
        print(sid2,grade2)
        line2 = file2.readline().split()
  else:
    if len(line1) == 2 and len(line2) == 0:
      sid1,grade1 = line1
      print(sid1,grade1)
      line1 = file1.readline().split()
    else:
      sid2,grade2 = line2
      print(sid2,grade2)
      line2 = file2.readline().split()

file1.close()
file2.close()