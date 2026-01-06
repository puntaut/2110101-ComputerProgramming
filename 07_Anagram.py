def anagram(s):
  d = {}
  for ch in s:
    ch = ch.lower()
    if 'a' <= ch <= 'z':
      if ch not in d:
        d[ch] = 1
      else:
        d[ch] += 1
  l = list(d.keys())
  l.sort()
  anagram = [[key,d[key]] for key in l]
  return anagram
i1 = input()
i2 = input()
if anagram(i1) == anagram(i2):
  print('YES')
else:
  print('NO')