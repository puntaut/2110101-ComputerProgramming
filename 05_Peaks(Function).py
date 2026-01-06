def peaks(x):
  l = []
  # x: list of floats (or ints)
  # returns: list of indexes of peaks
  for i in range(1,len(x)-1):
    if x[i-1] < x[i] and x[i+1] < x[i]:
      l.append(i)
  return l

exec(input())