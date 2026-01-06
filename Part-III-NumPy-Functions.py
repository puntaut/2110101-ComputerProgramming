import numpy as np

def eq(A, B, p):
  C = (A == B)
  event = np.sum(C)
  sample = len(C.flatten())
  if (event/sample)*100 >= p:
    return True
  else:
    return False
# print(eq(np.array([1,2]),np.array([1,0]),50))
# print(eq(np.array([[[1,2]]]),np.array([[[1,1]]]),51))

def closest_point_indexes(points, p):
  d = np.sum((points-p)**2, axis = 1)**(1/2)
  m = np.min(d)
  indices = np.where(abs(d-m) <= 10e-5)[0]
  return indices
# print(closest_point_indexes(np.array([[9,9],[1,2]]),np.array([1,1])))
# print(closest_point_indexes(np.array([[0,3],[3,0]]),np.array([1,1])))

def number_of_inversions(A):
  u = A.reshape((1,len(A)))
  ut = u.T
  b = np.tril((ut < u), k = -1)
  count = np.sum(b)
  return count
# print(number_of_inversions(np.array([1,2,3,4,5])))
# print(number_of_inversions(np.array([5,4,3,2,1])))
# print(number_of_inversions(np.array([1,3,5,2,4,6])))


exec(input().strip()) # ตอ้ งมคี าสั่งนี้ ตรงนี้ตอนสง่ ให้Grader ตรวจ