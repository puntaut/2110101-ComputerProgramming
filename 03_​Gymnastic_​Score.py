score = [float(e) for e in input().split()]
s = score[0]
max_score = score[0]
min_score = score[0]
for i in range(len(score)-1):
  s += score[i+1]
  if score[i+1] > max_score:
    max_score = score[i+1]
  elif score[i+1] < min_score:
    min_score = score[i+1]
avg = (s - (max_score+min_score))/(len(score)-2)
print(round(avg,2))