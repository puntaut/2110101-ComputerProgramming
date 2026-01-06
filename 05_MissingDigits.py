x = input()
l = [str(i) for i in range(10)]
# l = []
ans = []
# print(l)
for ch in l:
  if x.find(ch) == -1:
    ans.append(ch)
if len(ans) == 0:
  print('None')
else:
  ans.sort()
  ans_string = ','.join(ans)
  print(ans_string)