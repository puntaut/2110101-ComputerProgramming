def first_fit(L, e): # น ำ e ใสรำยกำรย่อยใ ่ น L ด ้วยวิธี first fit
  # d = {key: list for key,list in enumerate(L)}
  if len(L) >= 1:
    is_success = False
    for pt in L:
      if sum(pt) + e <= 100:
        pt.append(e)
        is_success = True
        break
    if not is_success:
      L.append([e])
  else:
    L.append([e])
  return L

# L=[[50],[90]];first_fit(L,10);print(L)

def best_fit(L, e): # น ำ e ใสรำยกำรย่อยใ ่ น L ด ้วยวิธี best fit
  d = {}
  if len(L) >= 1:
    is_success = False
    for i,pt in enumerate(L):
      if sum(pt) + e <= 100:
        remain = 100 - sum(pt) - e
        d[i] = remain
        is_success = True
    if is_success:
      min_ind = min(d.keys(), key = lambda k: d[k])
      L[min_ind].append(e)
    else:
      L.append([e])
  else:
    L.append([e])
  return L

# L=[[50],[90]];best_fit(L,10);print(L)

def partition_FF(D): # คืนลิสต์ของลิสต์ที่ได ้จำกกำรแบ่งข ้อมูลใน D ด ้วย first fit
  u = D
  partition = []
  while len(u) != 0:
    check = u.pop(0)
    is_success = False
    for pt in partition:
      if check + sum(pt) <= 100:
        pt.append(check)
        is_success = True
        break
    if not is_success:
      # for i in range(len(u)):
      #   if check + u[i] <= 100:
      #     partition.append([check,u.pop(i)])
      #     is_success = True
      #     break
      # if not is_success:
        # partition.append([check])
      partition.append([check])
  return partition

# print(partition_FF([50,90,10,80,50,20]))

def partition_BF(D): # คืนลิสต์ของลิสต์ที่ได ้จำกกำรแบ่งข ้อมูลใน D ด ้วย best fit
  u = D
  partition = []
  while len(u) != 0:
    check = u.pop(0)
    d = {}
    is_success = False
    for i,pt in enumerate(partition):
      if check + sum(pt) <= 100:
        remain = 100 - (check + sum(pt))
        d[i] = remain
        if not is_success:
          is_success = True
    if is_success:
      ind = min(d.keys(), key = lambda k: d[k])
      partition[ind].append(check)
    else:
      # for i in range(len(u)):
      #   if check + u[i] <= 100:
      #     partition.append([check,u.pop(i)])
      #     is_success = True
      #     break
      # if not is_success:
        # partition.append([check])
      partition.append([check])
  return partition

# print(partition_BF([50,90,10,80,50,20]))

# # Test Case
# L=[];first_fit(L,10);print(L)
# L=[];best_fit(L,10);print(L)
# L=[[95]];first_fit(L,10);print(L)
# L=[[95]];best_fit(L,10);print(L)
# L=[[10],[20],[30],[40]];first_fit(L,69);print(L)

# L=[[10,89],[80,20],[40,10],[30,25],[10]];first_fit(L,40);print(L)