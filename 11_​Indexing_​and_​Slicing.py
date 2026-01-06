import numpy as np
# A is a 2-d array
def get_column_from_bottom_to_top( A, c ):
  x = np.array(A)
  return x[::-1,c]

def get_odd_rows( A ):
  x = np.array(A)
  return x[1::2,]

def get_even_column_last_row( A ):
  x = np.array(A)
  return x[-1,::2]

def get_diagonal1( A ): # A is a square matrix
  x = np.array(A)
  return np.diagonal(x)

def get_diagonal2( A ): # A is a square matrix
  x = np.array(A)
  return np.diagonal(np.fliplr(x))

# A=np.array([[1,2],[3,4]]);print(get_column_from_bottom_to_top(A,1))
# A=np.array([[1,2],[3,4],[5,6],[7,8]]);print(get_odd_rows(A))
# A=np.array([[1,2,3],[4,5,6]]);print(get_even_column_last_row(A)) 
# A=np.array([[1,2,3],[4,5,6],[7,8,9]]);print(get_diagonal1(A))
# A=np.array([[1,2,3],[4,5,6],[7,8,9]]);print(get_diagonal2(A))

exec(input().strip())