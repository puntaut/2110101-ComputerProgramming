x = [int(e) for e in input().split()]
n = len(x)-2
count = 0
for i in range(n):
  if x[i] < x[i+1] and x[i+2] < x[i+1]:
    count += 1
print(count)