encrypted_lines = []
while True:
  line = input()
  if line == 'end':
    break
  encrypted_line = ''
  for ch in line:
    if 'A' <= ch <= 'Z':
      encrypted_line += chr(ord('A')+((ord(ch)-ord('A')+13)%26))
    elif 'a' <= ch <= 'z':
      encrypted_line += chr(ord('a')+((ord(ch)-ord('a')+13)%26))
    else:
      encrypted_line += ch
  encrypted_lines.append(encrypted_line)
print('\n'.join(encrypted_lines))