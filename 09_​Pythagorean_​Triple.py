def gcd(a,b):
  while b != 0:
    a,b = b, a%b
  return a

def is_coprime(a, b, c):
  if gcd(gcd(a,b),gcd(b,c)) == 1:
    return True
  else:
    return False

def primitive_Pythagorean_triples(max_len):
  l = []
  for c in range(5,max_len+1):
    for b in range(c):
      for a in range(b):
        if a**2 + b**2 == c**2:
          if is_coprime(a, b, c):
            l.append([a,b,c])
          # else:
          #   g = gcd(gcd(a,b),gcd(b,c))
          #   a //= g
          #   b //= g
          #   c //= g
  l.sort(key = lambda e: (e[2],e[0]))
  return l

# print(is_coprime(3,4,12), is_coprime(5,15,45),is_coprime(7,6,5),is_coprime(2,2,2))
# print(primitive_Pythagorean_triples(3))
# print(primitive_Pythagorean_triples(37))
# print(primitive_Pythagorean_triples(100)[-10:])
# print(primitive_Pythagorean_triples(197)[-10:])
# # print(is_coprime(2,3,6),is_coprime(2,4,8))
# # print(primitive_Pythagorean_triples(10)) 
# # print(primitive_Pythagorean_triples(100))