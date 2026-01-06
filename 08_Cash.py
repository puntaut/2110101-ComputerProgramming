def total(pocket):
  cash = 0
  for bn in pocket:
    cash += bn * pocket[bn]
  return cash

def take(pocket, money_in):
  for bn in money_in:
    if bn in pocket:
      pocket[bn] += money_in[bn]
    else:
      pocket[bn] = money_in[bn]

def pay(pocket, amt):
  l = [k for k in pocket]
  f_pocket = {}
  l.sort()
  l = l[::-1]
  if amt == 0:
    return pocket # pay 0 amount of money
  for bn in l:
    if pocket[bn]*(bn) < amt:
      n = pocket[bn]
      amt -= pocket[bn]*(bn)
      pocket[bn] = 0
      f_pocket[bn] = n
    else: # pocket[bn]*(bn) >= amt:
      n = amt//bn
      amt %= bn
      pocket[bn] -= n
      f_pocket[bn] = n
      if amt == 0:
        return pocket # pay full amount of money (JustEnough Case & RemainNothing Case)
  return f_pocket # NotEnough Case

# Test Case 01-13
print("01 --> ", end = "")
print(total({}))

print("02 --> ", end = "")
print(total({1000:2, 100:3, 50:1, 5:2, 2:5, 1:9}))

print("03 --> ", end = "")
print(total({1000:0, 100:0, 50:0, 5:0, 2:0, 1:0}))

print("04 --> ", end = "")
p={}
take(p,{100:2, 1:3})
print(p)

print("05 --> ", end = "")
p={100:2, 1:3}
take(p,{100:2, 1:3, 10:5, 5:8})
print(p)

print("06 --> ", end = "")
p={100:2, 1:3}
take(p,{100:2, 1:3, 10:5, 5:8, 2:0})
print(p)

print("07 --> ", end = "")
p={10:5, 1:7}
print(pay(p, 42))

print("08 --> ", end = "")
p={100:3, 10:5, 5:10, 1:7}
print(pay(p, 42))

print("09 --> ", end = "")
p={100:3, 10:5, 5:10, 1:7}
print(pay(p, 52))

print("10 --> ", end = "")
p={100:3, 10:5, 5:10, 1:7}
print(pay(p, 97))

print("11 --> ", end = "")
p={100:3, 10:5, 5:10, 1:7}
print(pay(p, 68))

print("12 --> ", end = "")
p={100:3, 10:5, 5:10, 1:7}
print(pay(p, 10000))

print("13 --> ", end = "")
p={100:3, 10:5, 5:10, 1:7}
print(pay(p, 407))
