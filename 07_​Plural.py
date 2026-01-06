def singular2plural(word):
  pword = ''
  if word[-1] in 'sxh':
    if word[-1] == 'h':
      if word[-2] == 'c':
        pword = word + 'es'
      else:
        pword = word + 's'
    else:
      pword = word + 'es'
  elif word[-1] == 'y':
    if word[-2] in 'aeiou':
      pword = word + 's'
    else:
      pword = word[:-1:] + 'ies'
  else:
    pword = word + 's'
  return pword

word = input().strip()
print(singular2plural(word))