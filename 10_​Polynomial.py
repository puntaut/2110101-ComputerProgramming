def l2d(p):
  u = {}
  for c,n in p:
    u[n] = c
  return u

def add_poly(p1, p2):
  u = dict([(n,c) for c,n in p1])
  for c,n in p2:
    if n in u:
      u[n] += c
    else:
      u[n] = c
  print(u)
  result = [(c,n) for n,c in sorted(u.items(), key = lambda x: x[0], reverse = True) if c != 0]
  return result
  # u = {}
  # p1_d = l2d(p1)
  # p2_d = l2d(p2)
  # p1p2intersect = (p1_d).keys() & (p2_d).keys()
  # p1p2union = (p1_d).keys() | (p2_d).keys()
  # for key in p1p2union:
  #   if key in p1p2intersect:
  #     u[key] = p1_d[key] + p2_d[key]
  #   elif key in p1_d:
  #     u[key] = p1_d[key]
  #   else:
  #     u[key] = p2_d[key]
  # result = [(c,n) for n,c in sorted(u.items(), key = lambda x: x[0], reverse = True) if c != 0]
  # return result

p1 = [(3,6),(2,4),(1,1),(-1,0)]
p2 = [(3,4),(-1,1)]
print(add_poly(p1, p2))


# def mult_poly(p1, p2):
#   u = {}
#   for c1, n1 in p1:
#     for c2, n2 in p2:
#       if (n1+n2) not in u:
#         u[n1+n2] = c1 * c2
#       else:
#         u[n1+n2] += c1 * c2
#   result = [(c,n) for n, c in sorted(u.items(), key = lambda x: x[0], reverse = True) if c != 0]
#   return result

# p1 = [(3,6),(2,4)]
# p2 = [(1,4),(-1,2)]
# print(mult_poly(p1, p2))

# p1 = [(3,6),(2,4),(1,1),(-1,0)]
# p2 = [(-3,6),(-2,4),(-1,1),(-9,0)]
# print(add_poly(p1, p2),add_poly(p2,p1))
