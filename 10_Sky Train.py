neighbor = set()
stated = {}
path = {}

while True:
  x = input()
  if len(x.split()) == 2:
    neighbor.add(tuple(x.split()))
  else:
    start = x
    break
def insert_path(e,path):
  u = path
  if e[0] in u:
    u[e[0]].add(e[1])
  else:
    u[e[0]] = {e[1]}
  if e[1] in u:
    u[e[1]].add(e[0])
  else:
    u[e[1]] = {e[0]}
  return u
for e in neighbor:
  path = insert_path(e,path)

def find_secondary_neighbor(path, start):
  if start not in path:
    return {start}
  u = path[start]
  for primary_neighbor in path[start]:
    u = u | path[primary_neighbor]
  return u

for city in sorted(find_secondary_neighbor(path, start)):
  print(city)
