def input2list():
  u = []
  # word_list = input().split()
  word = input()
  word2 = ''
  for ch in word:
    ch = ch.lower()
    if not (('a' <= ch <= 'z') or ('0' <= ch <= '9')):
      word2 += ' '
    else:
      word2 += ch
  word2 = word2.strip()
  word_list = word2.split()
  for i in range(len(word_list)):
    s = ''
    if i == 0:
      for ch in (word_list[i]):
        ch = ch.lower()
        if ('a' <= ch <= 'z') or ('0' <= ch <= '9'):
          s += ch
        else:
          pass
      u.append(s)
    else:
      for ch in (word_list[i]):
        ch = ch.lower()
        if ('a' <= ch <= 'z') or ('0' <= ch <= '9'):
          s += ch
        else:
          pass
      s = s[0].upper()+s[1::]
      u.append(s)
  return ''.join(u)
print(input2list())