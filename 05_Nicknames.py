n = int(input())
l = []
name2nickname = {'Robert': 'Dick', 'William': 'Bill', 'James': 'Jim', 'John': 'Jack', 'Margaret': 'Peggy', 'Edward': 'Ed', 'Sarah': 'Sally', 'Andrew': 'Andy', 'Anthony': 'Tony', 'Deborah': 'Debbie'}
nickname2name = {'Dick': 'Robert', 'Bill': 'William', 'Jim': 'James', 'Jack': 'John', 'Peggy': 'Margaret', 'Ed': 'Edward', 'Sally': 'Sarah', 'Andy': 'Andrew', 'Tony': 'Anthony', 'Debbie': 'Deborah'}
for i in range(n):
  x = input()
  l.append(x)
for x in l:
  if x in name2nickname:
    print(name2nickname[x])
  elif x in nickname2name:
    print(nickname2name[x])
  else:
    print('Not found')