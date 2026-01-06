import math as m

def find_square_list(order):
  u = []
  for i in range(1,order+1):
    if m.ceil(i**(1/2)) == m.floor(i**(1/2)):
      u.append(i)
    else:
      pass
  return u[::2]

# print(find_square_list(49))

def pos_translation(group,sub_group,member_num):
  if group == 0:
    return (0,0)
  match sub_group:
    case 0:
      # (0,1)+(group-1)(1,1)
      a = group-1 + (-member_num)
      b = group
    case 1:
      # (-1,0)+(group-1)(-1,1)
      a = -group
      b = group-1 + (-member_num)
    case 2:
      # (0,-1)+(group-1)(-1,-1)
      a = 1-group + (member_num)
      b = -group
    case 3:
      # (1,0)+(group-1)(1,-1)
      a = group
      b = 1-group + (member_num)
  return (a,b)

def find_ab(order,n):
  square_list = find_square_list(n**2)
  for i,square in enumerate(square_list):
    if order < square:
      group = i
      break
    else:
      continue
  if group == 0:
    n_group = 1
    sub_group = 0
    member_num = 0
  else:
    n_group = square_list[group]-square_list[group-1]
    sub_group = (order - square_list[group-1]) // (n_group/4)
    member_num = (order - square_list[group-1]) % (n_group/4)
  a = (n-1)/2 + pos_translation(group,sub_group,member_num)[0]
  b = (n-1)/2 + pos_translation(group,sub_group,member_num)[1]
  a = int(a); b = int(b)
  return (a,b)

def spiral_square(n): # n is a positive odd number
  m = [[0 for _ in range(n)] for _ in range(n)]
  for order in range(n**2):
    a,b = find_ab(order,n)
    m[a][b] = order + 1
  return m

S = spiral_square(13)

def print_square(S):
  for i in range(len(S)):
    print(' '.join([(2*' '+str(e))[-3:] for e in S[i]]))

print_square(S)
# exec(input().strip())