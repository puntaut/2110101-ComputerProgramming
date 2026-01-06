def read_matrix():
  m = []
  nrows = int(input())
  for k in range(nrows):
    x = input().split()
    r = []
    for e in x:
      r.append( float(e) )
    m.append(r)
  return m

def mult_c(c, A):
  m = []
  for row in A:
    x = []
    for e in row:
      x.append(c*e)
    m.append(x)
  return m

def tranpose(A):
  m = []
  for col in range(len(A[0])):
    rows = []
    for row in range(len(A)):
      rows.append(A[row][col])
    m.append(rows)
  return m

# def mult(A, B):
#   tB = tranpose(B)
#   m = []
#   for i in range(len(A)):
#     m_row = []
#     for j in range(len(tB)):
#       m_ij = 0
#       for k in range(len(A[i])):
#         m_ij += A[i][k]*tB[j][k]
#       m_row.append(m_ij)
#     m.append(m_row)
#   return m

def mult(A, B):
  m = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]
  for i in range(len(A)):
    for j in range(len(B[0])):
      for k in range(len(A[0])):
        m[i][j] += A[i][k] * B[k][j]
  return m

A=read_matrix();B=read_matrix();print(mult(A,B))
# exec(input().strip())