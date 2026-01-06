word = input()
sentence = input()
# n_word = len(word)
# n_sentence = len(sentence)
# count = 0
# for i in range(n_sentence-(n_word-1)):
#   if word == sentence[i:i+n_word:]:
#     count += 1
# print(count)
s = ''
for c in sentence:
  if c in ['"', '(', ')', ',', '.', "'"]:
    s += ' '
  else:
    s += c

count = 0
l = s.split()
for w in l:
  if w == word:
    count += 1
print(count)