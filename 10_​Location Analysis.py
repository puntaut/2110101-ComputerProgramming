def pid_insert(pid2city, pid, city_list):
  u = pid2city
  if pid not in u:
    u[pid] = city_list
  else:
    u[pid].update(city_list)
  return u

def city_insert(city2pid, pid, city_list):
  u = city2pid
  for city in city_list:
    if city not in u:
      u[city] = {pid}
    else:
      u[city].add(pid)
  return u

def pid_same_place(pid2city, city2pid, check_pid):
  s = set()
  for city in pid2city[check_pid]:
    s.update(city2pid[city])
  return s

pid2city = {}
city2pid = {}

n = int(input())
pid_list = []
for i in range(n):

  x = input()
  city_list = set(x.split(':')[1].strip().split(', '))
  pid = x.split(':')[0]
  pid_list.append(pid)
  pid2city = pid_insert(pid2city, pid, city_list)
  city2pid = city_insert(city2pid, pid, city_list)

check_pid = input().strip()

if len(pid_list) == 1:
  print('Not Found')
else:
  for pid in pid_list:
    if pid in pid_same_place(pid2city, city2pid, check_pid) and pid != check_pid:
      print(pid)