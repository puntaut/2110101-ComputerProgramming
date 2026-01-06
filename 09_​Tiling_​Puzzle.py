def row_number(t, e): # return row number of t containing e (top row is row #0)
  for i,l in enumerate(t):
    if e in l:
      return i
    
# print(row_number([[0,8,7],[6,5,4],[3,2,1]], 0))

def flatten(t): # return a list of ints converted from list of lists of ints t
  u = []
  for l in t:
    for e in l:
      if e != 0:
        u.append(e)
  return u

# print(flatten([[0,8,7],[6,5,4],[3,2,1]]))

def inversions(x): # return the number of inversions of list x
  count = 0
  for i in range(len(x)):
    for j in range(i):
      if x[j] > x[i]:
        count += 1
  return count

# print(inversions([8,7,6,5,4,3,2,1]))

def solvable(t): # return True if tiling t (list of lists of ints) is solvable
  if len(t) % 2 == 1:
    if inversions(flatten(t)) % 2 == 0:
      return True
    else:
      return False
  else:
    if inversions(flatten(t)) % 2 == 1:
      if row_number(t,0) % 2 == 0:
        return True
      else:
        return False
    else:
      if row_number(t,0) % 2 == 1:
        return True
      else:
        return False

# print(solvable([[0,8,7],[6,5,4],[3,2,1]]))

# exec(input().strip()) # do not remove this line
print(solvable([[0,3,2],[4,1,7],[8,5,6]]))
# print(solvable([[1,2],[0,3]]),solvable([[0,2],[3,1]]))
# print(solvable([[1,3,2],[4,0,7],[8,5,6]]),solvable([[0,3,2],[4,1,7],[8,5,6]]))
# print(solvable([[1,2,3,4],[8,7,6,9],[0,10,11,5],[13,12,15,14]]),solvable([[1,2,3,4],[8,7,6,5],[9,10,11,12],[13,0,15,14]]))
# print(solvable([[0,1,3,3],[4,8,7,6],[9,10,11,5],[13,12,15,14]]),solvable([[1,2,3,4],[8,7,0,5],[9,10,11,12],[13,6,15,14]]))