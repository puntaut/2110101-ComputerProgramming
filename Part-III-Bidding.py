n = int(input())
product2tradinginfo = {}
persons = []
products = []
def add_person(persons, person):
  u = persons
  if person not in u:
    persons.append(person)
  return u

def add_product(products, product):
  u = products
  if product not in products:
    products.append(product)
  return u

def bid( product2tradinginfo, person, product, price ):
  u = product2tradinginfo
  if product not in u:
    u[product] = [ (person, price) ]
  else:
    for i in range(-1,-len(u[product])-1,-1):
      if u[product][i][0] == person:
        u[product].pop(i)
        break
    u[product].append( (person, price) )
  return u

def withdraw( product2tradinginfo, person, product ):
  u = product2tradinginfo
  if product in u:
    for i in range(-1,-len(u[product])-1,-1):
      if u[product][i][0] == person:
        u[product].pop(i)
        if len(u[product]) == 0:
          u.pop(product)
        break
  else:
    pass
  return u

for i in range(n):
  x = input().split()
  if len(x) == 4 and x[0] == 'B':
    person,product,price = x[1::]
    price = int(price)
    persons = add_person(persons, person); products = add_product(products, product)
    product2tradinginfo = bid( product2tradinginfo, person, product, price )
  elif len(x) == 3 and x[0] == 'W':
    person,product = x[1::]
    persons = add_person(persons, person); products = add_product(products, product)
    product2tradinginfo = withdraw( product2tradinginfo, person, product )
persons.sort(); products.sort()

# print(product2tradinginfo)
winning_dict = {}
for product in product2tradinginfo:
  i,winner_tuple = max(enumerate(product2tradinginfo[product]), key = lambda x: (x[1][1],-x[0])) # highest bid price & lowest index
  if winner_tuple[0] not in winning_dict:
    winning_dict[winner_tuple[0]] = {(product,winner_tuple[1])}
  else:
    winning_dict[winner_tuple[0]].add((product,winner_tuple[1]))

for person in sorted(persons):
  if person in winning_dict:
    total = 0
    l = []
    for product,price in winning_dict[person]:
      total += price
      l.append(product)
    l.sort()
    ps = ' '.join(l)
    print(f'{person}: ${total} -> {ps}')
  else:
    print(f'{person}: $0')
