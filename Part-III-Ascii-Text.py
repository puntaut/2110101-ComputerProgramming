import numpy as np

file_name = input().strip()
f = open(file_name,'r')
m = []
for line in f:
  line = line.strip()
  s = list(line)
  m.append(s)
array = np.array(m)
ord_array = np.ndarray(array.size)
ord_array = np.vectorize(ord)(array)
c = ~(np.max(ord_array, axis = 0) == np.min(ord_array, axis = 0))
x = np.arange(len(c))
strip_indices = x[c]
# print(c)
# print(x[c])
# print(array[:,x[c]])
def array2print(array):
  for row in array:
    s = ''
    for ch in row:
      s += ch
    print(s)

def strip_all(array,strip_indices):
  u = array[:,strip_indices]
  array2print(u)

def strip(array,strip_indices):
  u = array[:,strip_indices[0]:strip_indices[-1]+1:]
  array2print(u)

def lstrip(array,strip_indices):
  u = array[:,strip_indices[0]::]
  array2print(u)

def rstrip(array,strip_indices):
  u = array[:,:strip_indices[-1]+1:]
  array2print(u)

mode = input()
if mode == 'LSTRIP':
  lstrip(array,strip_indices)
elif mode == 'RSTRIP':
  rstrip(array,strip_indices)
elif mode == 'STRIP':
  strip(array,strip_indices)
elif mode == 'STRIP_ALL':
  strip_all(array,strip_indices)
else:
  print('Invalid command')


