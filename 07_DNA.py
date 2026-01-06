dna = input().upper()
operation = input()
dnastr = 'ATCG'

if operation == "D":
  key = input()
  n = 0
  for i in range(len(dna)-1):
    if key == dna[(i):(i+2):1]:
      n += 1
  for e in dna:
    if dnastr.find(e) == -1:
      n = "Invalid DNA"
      break
  print(n)
elif operation == "R":
  ans = ''
  for e in dna:
    if dnastr.find(e) == 0:
      ans += dnastr[1]
    elif dnastr.find(e) == 1:
      ans += dnastr[0]
    elif dnastr.find(e) == 2:
      ans += dnastr[3]
    elif dnastr.find(e) == 3:
      ans += dnastr[2]
    else :
      print('Invalid DNA')
      break
  print(ans[::-1])
elif operation == "F":
  a = 0
  t = 0
  c = 0
  g = 0
  for e in dna:
    if dnastr.find(e) == 0:
      a += 1
    elif dnastr.find(e) == 1:
      t += 1
    elif dnastr.find(e) == 2:
      c += 1
    elif dnastr.find(e) == 3:
      g += 1
    else :
      print('Invalid DNA')
      break
  stringlist = ['A='+str(a), 'T='+str(t), 'G='+str(g), 'C='+str(c)]
  print(', '.join(stringlist))
