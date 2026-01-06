import numpy as np
def peak_indexes(x):
  peak = (x[:-2] < x[1:-1]) & (x[1:-1] > x[2:])
  return np.where(peak)[0] + 1

def main():
  d = np.array([float(e) for e in input().split()])
  pos = peak_indexes(d)
  if len(pos) > 0:
    print(", ".join([str(e) for e in pos]))
  else:
    print("No peaks")

print(peak_indexes(np.array([1,2,3,4])))
# exec(input().strip()) # Don't remove this line