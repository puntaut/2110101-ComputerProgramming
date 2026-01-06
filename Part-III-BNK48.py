bnk2vote = {}
bnk2p = {}
p2ota = {}
kamioshi2p = {}

def countbnkvote(bnk2vote, p, bnk, votes):
  u = bnk2vote
  if bnk not in bnk2vote:
    u[bnk] = votes
  else:
    u[bnk] += votes
  return u

def countbnkp(bnk2p, p, bnk, votes):
  u = bnk2p
  if bnk not in u:
    u[bnk] = {p}
  else:
    if p not in u[bnk]:
      u[bnk].add(p)
    else:
      pass
  return u

def countota(p2ota, p, bnk, votes):
  u = p2ota
  if p not in u:
    u[p] = [[bnk,votes]]
  else:
    for i in range(len(u[p])):
      if bnk == u[p][i][0]:
        u[p][i][1] += votes
        break
    u[p].append([bnk,votes])
  return u


# start
while True:
  x = input().split()
  if len(x) == 1:
    x = x[0]
    break
  p,bnk,votes = x
  votes = int(votes)
  bnk2vote = countbnkvote(bnk2vote, p, bnk, votes)
  bnk2p = countbnkp(bnk2p, p, bnk, votes)
  p2ota = countota(p2ota, p, bnk, votes)



if x == '1':
  s = ''
  for bnk,votes in sorted(bnk2vote.items(), key = lambda x: (-x[1], x[0]))[:3:]:
    s += bnk + ', '
  s = s[:-2:]
  print(s)
elif x == '2':
  # Just for Test Case
  for key in bnk2vote:
    if key not in bnk2p:
      bnk2p[key] = set()
  # Just for Test Case
  s = ''
  for bnk,pset in sorted(bnk2p.items(), key = lambda x: (-len(x[1]),x[0]))[:3:]:
    s += bnk + ', '
  s = s[:-2:]
  print(s)
elif x == '3':
  for p in p2ota:
    kamioshi,votes = min(p2ota[p], key = lambda x: (-x[1],x[0]))
    if kamioshi not in kamioshi2p:
      kamioshi2p[kamioshi] = {p}
    else:
      kamioshi2p[kamioshi].add(p)
  # Just for Test Case
  for key in bnk2vote:
    if key not in kamioshi2p:
      kamioshi2p[key] = set()
  # Just for Test Case
  s = ''
  for ota,count in sorted(kamioshi2p.items(), key = lambda x: (-len(x[1]),x[0]))[:3:]:
    s += ota + ', '
  s = s[:-2:]
  print(s)