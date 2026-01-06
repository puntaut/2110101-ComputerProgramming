import numpy as np

def sum_2_rows( M ):
  M = M[::2,:] + M[1::2,:]
  return M
print(sum_2_rows(np.arange(36).reshape(6,6)))

def sum_left_right( M ):
  n = len(M[0])
  M = M[:,:n//2:] + M[:,n//2:n:]
  return M
print(sum_left_right(np.arange(36).reshape(6,6)))

def sum_upper_lower( M ):
  n = len(M)
  M = M[:n//2:,:] + M[n//2:n:,:]
  return M
print(sum_upper_lower(np.arange(36).reshape(6,6)))

def sum_4_quadrants( M ):
  a = len(M)
  b = len(M[0])
  M = M[:a//2:,:b//2:] + M[:a//2:,b//2::] + M[a//2::,:b//2:] + M[a//2::,b//2::]
  return M
print(sum_4_quadrants(np.arange(36).reshape(6,6)))

def sum_4_cells( M ):
  M = M[::2,::2] + M[1::2,::2] + M[::2,1::2] + M[1::2,1::2]
  return M
print(sum_4_cells(np.arange(36).reshape(6,6)))

def count_leap_years( years ):
  u = years - 543
  M = ((u % 4 == 0) & (u % 100 != 0)) | (u % 400 == 0)
  count = np.sum(M)
  return count
print(count_leap_years(np.array([2543,2559,2560])))

# exec(input().strip()) # ตอ้ งมคี าสั่งนี้ ตรงนี้ตอนสง่ ให้Grader ตรวจ