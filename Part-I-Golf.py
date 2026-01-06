import math

sum_improved_stroke = 0
sum_par = 0
sum_stroke = 0
for i in range(9):
  par,stroke,handicap = [int(e) for e in input().split()]
  sum_par += par
  sum_stroke += stroke
  if handicap == 1:
    if par + 2 > stroke:
      sum_improved_stroke += stroke
    else:
      sum_improved_stroke += par+2
handicap_score = math.floor(0.8*((1.5*sum_improved_stroke)-sum_par))
print(sum_stroke)
print(handicap_score)
print(sum_stroke-handicap_score)