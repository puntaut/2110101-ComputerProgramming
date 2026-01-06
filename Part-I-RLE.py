def str2list(string):
  l = []
  n = len(string)
  if n == 0:
    return l
  elif n == 1:
    l.append([string[0],1])
    return l
  else:
    check = string[0]
    count = 1
    for i in range(n-1):
      if string[i+1] == check:
        count += 1
      else:
        l.append([check,count])
        check = string[i+1]
        count = 1
    l.append([check,count])
    return l

def l2RLE(l):
  tmp = []
  for [check,count] in l:
    tmp.append(check)
    tmp.append(str(count))
  return ' '.join(tmp)

def str2RLE(string):
  return l2RLE(str2list(string))

def RLE2str(rle):
  l = rle.split()
  s = ''
  for i in range(0,len(l),2):
    s += l[i]*(int(l[i+1]))
  return s

mode = input()
if mode == 'str2RLE':
  string = input()
  print(str2RLE(string))
elif mode == 'RLE2str':
  rle = input()
  print(RLE2str(rle))
else:
  print('Error')