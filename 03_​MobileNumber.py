def is_mobile_number(number):
 # number เป็นสตริงเก็บหมายเลข (ภายในสตริงมีแต่ตัวเลขแน่ ๆ)
 # คืน True ถ้า number เป็นหมายเลขโทรศัพท์ถา้ไม่เป็น คืน False
  num = ['06','08','09']
  if len(number) == 10:
    for nn in num:
      if number[:2:] == nn:
        return True
    return False
  else:
    return False

num = input()
if is_mobile_number(num):
  print('Mobile number')
else:
  print('Not a mobile number')