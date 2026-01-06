num = input().split()
num.sort(key=int)
p = 0
l = []
l.append(int(num[0]))
p += 1
for i in range(len(num)-1) :
  if num[i] != num[i+1] :
    l.append(int(num[i+1]))
    p += 1
if len(l) >= 10 :
  l = l[0:10:1]
print(p)
print(l)