n = int(input())
p1_score = 0
p2_score = 0
tie = 0
r = 0
dict = { 'R':0,'S':1,'P':2 }
list = [
  [ 0, 1,-1],\
  [-1, 0, 1],\
  [ 1, -1, 0]
]

while r < 3*n:
  player1,player2 = input().split()
  if list[dict[player1]][dict[player2]] == 1:
    p1_score += 1
    if p1_score == n:
      print(p1_score,p2_score)
      print('Player 1 wins')
      break
  elif list[dict[player1]][dict[player2]] == -1:
    p2_score += 1
    if p2_score == n:
      print(p1_score,p2_score)
      print('Player 2 wins')
      break
  else:
    tie += 1
  r += 1
  if r == 3*n:
    print(p1_score,p2_score)
    print('Tie')
    break
