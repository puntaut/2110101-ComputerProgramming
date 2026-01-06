def findrowcolumn(matrix):
  row = len(matrix)
  column = len(matrix[0])
  return [row,column]

def quarterturn(matrix):
  row,column = findrowcolumn(matrix)
  m = []
  for i in range(column):
    s = ''
    for j in range(-1,-(row+1),-1):
      s += matrix[j][i]
    m.append(s)
  return m

def halfturn(matrix):
  row = findrowcolumn(matrix)[0]
  m = []
  for i in range(-1,-(row+1),-1):
    m.append(matrix[i][::-1])
  return m

def flip(matrix):
  row = findrowcolumn(matrix)[0]
  m = []
  for i in range(row):
    m.append(matrix[i][::-1])
  return m

def action(matrix,mode):
  match mode:
    case '90':
      return quarterturn(matrix)
    case '180':
      return halfturn(matrix)
    case 'flip':
      return flip(matrix)

def iscorrectsize(matrix):
  if len(matrix) == 1:
    return True
  for i in range(len(matrix)-1):
    if len(matrix[i]) != len(matrix[i+1]):
      return False
    else:
      return True

mode = input()
num = int(input())
matrix = []

for i in range(num):
  x = input()
  matrix.append(x)

if iscorrectsize(matrix):
  l = action(matrix,mode)
  for e in l:
    print(e)
else:
  print('Invalid size')