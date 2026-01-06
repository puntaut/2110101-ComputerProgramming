card = input().split()
operation = input()
n = len(card)
for i in range(len(operation)) :
  if operation[i] == "C" :
    t = []
    t = card[n//2:n:1] + card[0:n//2:1]
    card = t
  elif operation[i] == "S" :
    t = []
    for j in range(n//2) :
      t += [card[0:n//2:1][j]] + [card[n//2:n:1][j]]
    card = t
for i in range(n-1) :
  print(card[i], end=" ")
print(card[n-1])