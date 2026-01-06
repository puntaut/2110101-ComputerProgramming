n = int(input())
for i in range(n-1) :
  n1 = "." * (n-(i+1))
  n2 = "." * ((2*i)-1)
  print(n1,end = "")
  if i == 0 :
    print("*")
  else :
    print("*",end = "")
    print(n2,end = "")
    print("*")
n3 = "*" * ((2*n)-1)
print(n3)