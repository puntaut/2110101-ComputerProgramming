def pattern1( nrows, ncols ):
  l = [i + 1 for i in range( nrows * ncols )]
  m = []
  for i in range( nrows ):
    m.append(l[(i)*ncols:(i+1)*ncols:])
  return m

def pattern2( nrows, ncols ):
  l = [i + 1 for i in range( nrows * ncols )]
  m = []
  for i in range( nrows ):
    m.append(l[i::nrows])
  return m

def pattern3( N ):
  l = [i + 1 for i in range( N*(N+1)//2 )]
  x = [0] + [(N*(N+1)//2) - (i*(i-1)//2) for i in range(N,0,-1)]
  m = []
  for i in range(N):
    m.append((i)*[0]+l[x[i]:x[i+1]:])
  return m

def pattern4( N ):
  l = [i + 1 for i in range( N*(N+1)//2 )]
  x = [0] + [(i+1)*(i+2)//2 for i in range(N)]
  m = []
  cols = []
  for i in range(N):
    cols.append((l[x[i]:x[i+1]:][::-1]+(N-i-1)*[0]))
  for i in range(N):
    row = []
    for col in cols:
      row.append(col[i])
    m.append(row)
  return m

def pattern5( N ):
  l = [i + 1 for i in range( N*(N+1)//2 )]
  x = [0] + [(N*(N+1)//2 - i*(i-1)//2) for i in range(N,0,-1)]
  m = []
  cols = [[] for i in range(N)]
  for i in range(N):
    for j in range(-(N-i),0):
      cols[j].insert(0,l[x[i]:x[i+1]:][j])
    cols[i] += (N-i-1)*[0]
  for i in range(N):
    row = []
    for col in cols:
      row.append(col[i])
    m.append(row)
  return m

def pattern6( N ):
  l = [i + 1 for i in range( N*(N+1)//2 )]
  x = [0] + [(N*(N+1)//2 - i*(i-1)//2) for i in range(N,0,-1)]
  m = []
  cols = [[] for i in range(N)]
  for i in range(N):
    for j in range(-(N-i),0):
      if i % 2 == 0:
        cols[j].insert(0,l[x[i]:x[i+1]:][j])
      else:
        cols[j].insert(0,l[x[i]:x[i+1]:][::-1][j])
    cols[i] += (N-i-1)*[0]
  for i in range(N):
    row = []
    for col in cols:
      row.append(col[i])
    m.append(row)
  return m

print(pattern1(3,4))
print(pattern2(3,4))
print(pattern3(4))
print(pattern4(4))
print(pattern5(4))
print(pattern6(4))