v = input()
if len(v) <= 3 :
  print(v)
elif len(v) <= 6 :
  if len(v) == 4 :
    print(str(round(int(v)/(10**3), 1)) + "K")
  else :
    print(str(round(int(v)/(10**3))) + "K")
elif len(v) <= 9 :
  if len(v) == 7 :
    print(str(round(int(v)/(10**6), 1)) + "M")
  else :
    print(str(round(int(v)/(10**6))) + "M")
else :
  if len(v) == 10 :
    print(str(round(int(v)/(10**9), 1)) + "B")
  else :
    print(str(round(int(v)/(10**9))) + "B")