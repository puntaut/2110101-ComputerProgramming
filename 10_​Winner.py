n = int(input())
seen = set()
losers = set()
for i in range(n):
  winner,loser = input().split()
  if winner not in seen:
    seen.add(winner)
  if loser not in seen:
    seen.add(loser)
  if loser not in losers:
    losers.add(loser)
print(sorted(list(seen - losers)))
