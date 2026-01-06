password = input()
num = '01234567890'
letter = 'abcdefghijklmnopqrstuvwxyz'
line0 = '!@#$%^&*()_+'
line1 = 'qwertyuiop'
line2 = 'asdfghjkl'
line3 = 'zxcvbnm'
l = []

def has_8_digit(password) :
  if len(password) < 8 :
    l.append("Less than 8 characters")
    return False
  return True

def has_small_letter(password) :
  for e in password:
    if 'abcdefghijklmnopqrstuvwxyz'.find(e) != -1 :
      return True
  l.append("No lowercase letters")
  return False

def has_capital_letter(password) :
  for e in password:
    if 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.find(e) != -1 :
      return True
  l.append("No uppercase letters")
  return False

def has_number_letter(password) :
  for e in password:
    if '0123456789'.find(e) != -1 :
      return True
  l.append("No numbers")
  return False

def has_symbol_letter(password) :
  for e in password:
    if '!@#$%^&*()_+;:\'\"'.find(e) != -1 :
      return True
  l.append("No symbols")
  return False

def has_no_character_repetition(password) :
  for i in range(len(password)-3) :
    four_digit = password[i:i+4:1]
    if four_digit[0] == four_digit[1] and four_digit[1] == four_digit[2] and four_digit[2] == four_digit[3] :
      l.append("Character repetition")
      return False
  return True

def has_no_number_sequence(password) :
  for i in range(len(password)-3) :
    if num.find(password[i:i+4]) != -1 or num[::-1].find(password[i:i+4]) != -1 :
      l.append("Number sequence")
      return False
  return True

def has_no_letter_sequence(password) :
  for i in range(len(password)-3) :
    if letter.find(password[i:i+4].lower()) != -1 or letter[::-1].find(password[i:i+4].lower()) != -1 :
      l.append("Letter sequence")
      return False
  return True

def has_no_keyboard_pattern(password) :
  for i in range(len(password)-3) :
    if line0.find(password[i:i+4].lower()) != -1 or line0[::-1].find(password[i:i+4].lower()) != -1 :
      l.append("Keyboard pattern")
      return False
    elif line1.find(password[i:i+4].lower()) != -1 or line1[::-1].find(password[i:i+4].lower()) != -1 :
      l.append("Keyboard pattern")
      return False
    elif line2.find(password[i:i+4].lower()) != -1 or line2[::-1].find(password[i:i+4].lower()) != -1 :
      l.append("Keyboard pattern")
      return False
    elif line3.find(password[i:i+4].lower()) != -1 or line3[::-1].find(password[i:i+4].lower()) != -1 :
      l.append("Keyboard pattern")
      return False
  return True

has_8_digit(password)
has_small_letter(password)
has_capital_letter(password)
has_number_letter(password)
has_symbol_letter(password)
has_no_character_repetition(password)
has_no_number_sequence(password)
has_no_letter_sequence(password)
has_no_keyboard_pattern(password)

if len(l) == 0:
  print("OK")
else :
  print("\n".join(l))
