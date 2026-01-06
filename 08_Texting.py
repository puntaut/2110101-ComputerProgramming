t2n = { 'a': '2', 'b': '22', 'c': '222',\
        'd': '3', 'e': '33', 'f': '333',\
        'g': '4', 'h': '44', 'i': '444',\
        'j': '5', 'k': '55', 'l': '555',\
        'm': '6', 'n': '66', 'o': '666',\
        'p': '7', 'q': '77', 'r': '777', 's': '7777',\
        't': '8', 'u': '88', 'v': '888',\
        'w': '9', 'x': '99', 'y': '999', 'z': '9999',\
        ' ': '0'  }
n2t = {items[1]: items[0] for items in sorted(t2n.items(), key = lambda x: x[0])}

def clean_text(text):
  text = text.lower()
  s = ''
  for ch in text:
    if 'a' <= ch <= 'z' or ch == ' ':
      s += ch
    else:
      pass
  return s

def text2keys(text):
  text = clean_text(text)
  u = ''
  for ch in text:
    if ch in t2n:
      u += t2n[ch] + ' '
  return u[:-1:]

def keys2text(keys):
  u = ''
  l = keys.split()
  for num in l:
    if num in n2t:
      u += n2t[num]
  return u

print(text2keys("I am busy."))
print(keys2text("444 0 2 6 0 22 88 7777 999"))