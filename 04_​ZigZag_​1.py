n = 0
s = ""
x = ""
eiei = input() #bro I just doesn't need your number of input
while (True) :
  x = input()
  if (x == "Zig-Zag") or (x == "Zag-Zig") :
    break
  else :
    s += x
    s += " "
    n += 1
if n == 0 :
  print("Hello")
else :
  a = s.split()
  if x == "Zig-Zag" :
    for i in range(n) :
      i_min = (2*i) + ((i)%2)
      i_max = (2*i) + ((i+1)%2)
      if i == 0 :
        ans_min = int(a[i_min])
        ans_max = int(a[i_max])
      else :
        if int(a[i_min]) < ans_min :
          ans_min = int(a[i_min])
        if int(a[i_max]) > ans_max :
          ans_max = int(a[i_max])
    print(ans_min, ans_max)
  else :
    for i in range(n) :
      i_max = (2*i) + ((i)%2)
      i_min = (2*i) + ((i+1)%2)
      if i == 0 :
        ans_max = int(a[i_max])
        ans_min = int(a[i_min])
      else :
        if int(a[i_max]) > ans_max :
          ans_max = int(a[i_max])
        if int(a[i_min]) < ans_min :
          ans_min = int(a[i_min])
    print(ans_min, ans_max)