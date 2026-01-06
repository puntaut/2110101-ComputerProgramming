string = input()
s = ''
for c in string:
  if c in ['(',')','[',']']:
    if c == '(':
      s += '['
    elif c == ')':
      s += ']'
    elif c == '[':
      s += '('
    else:
      s += ')'
  else:
    s += c
print(s)