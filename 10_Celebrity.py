# R = { 'Ploy': {'Boy', 'Pat'},\
#  'Boy' : {'Pat', 'Eak'},\
#  'Pat' : set(),\
#  'Poom': {'Pat'},\
#  'Eak' : {'Pat'} }

def knows(R,x,y):
  # return True if x knows y
  if y in R[x]:
    return True
  else:
    return False

def is_celeb(R,x): # return True if a is celeb, otherwise return False
  # return False if x knows someone who is not him/herself
  if len(R[x]) > 1:
    return False
  else: # len(R[x]) == 1:
    if len(R[x]) == 0:
      for p in R:
        if p != x:
          if x not in R[p]:
            return False
      return True
    elif len(R[x]) == 1 and x in R[x]:
      for p in R:
        if p != x:
          if x not in R[p]:
            return False
      return True
    else:
      return False
    
  # return False if there exists someone in R who don't know x
  # otherwise return True

def find_celeb(R):
  for p in R:
    if is_celeb(R,p):
      return p
  return None
  # for each person x in the party
  # if x is celeb --> return x
  # if no celeb in the party --> return None
# print(find_celeb(R))

def read_relations() :
  # build a dictionary R from inputs
  # whose structure is shown in the example
  R = dict()
  while True:
    d = input().split()
    if len(d) == 1: break
    x,y = d
    if y not in R:
      R[y] = set()
    if x not in R:
      R[x] = {y}
    else:
      R[x].add(y)
  return R

def main():
  R = read_relations()
  c = find_celeb(R)
  if c == None :
    print('Not Found')
  else:
    print(c)
exec(input().strip()) # do not remove this line

# R={'C':{'A','B'},'A':{'B'},'B':{'B'}};print(is_celeb(R,'A'),is_celeb(R,'B'))
# print(find_celeb({'A':{'A'}}),find_celeb({'A':{'A'},'B':{'B'}}))