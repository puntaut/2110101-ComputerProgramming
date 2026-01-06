import numpy as np

def mult_table(nrows, ncols):
  column = np.arange(1,nrows+1).reshape(nrows,1)
  row = np.arange(1,ncols+1)
  return column * row

print(mult_table(2,2))
print(mult_table(3,4))
print(mult_table(12,12))