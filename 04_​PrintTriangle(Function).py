def print_triangle(h):
  for i in range(h-1) :
    n1 = "." * (h-(i+1))
    n2 = "." * ((2*i)-1)
    print(n1,end = "")
    if i == 0 :
      print("*")
    else :
      print("*",end = "")
      print(n2,end = "")
      print("*")
  n3 = "*" * ((2*h)-1)
  print(n3)
exec(input()) # DON'T remove this line