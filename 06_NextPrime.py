def is_prime(n):
  # ทดสอบว่า n เป็นจ านวนเฉพาะหรือไม่
  if n <= 1:
    return False
  for k in range(2,int(n**0.5)+1):
    if n%k == 0:
      return False
  return True
def next_prime(N):
  while not is_prime(N + 1):
    N += 1
  return N+1
  # คืนจ านวนเฉพาะตัวที่มีค่าน้อยสุดที่มากกว่า N

def next_twin_prime(N):
  n_prime = next_prime(N)
  while next_prime(n_prime) - n_prime != 2:
    n_prime = next_prime(n_prime)
  return (n_prime,n_prime+2)
  # คืนจ านวนเฉพาะสองค่าที่เป็น twin prime ที่มีค่าน้อยสุดที่มากกว่า N
  # twin prime คือจ านวนเฉพาะที่มีค่าต่างกัน 2 เชน่ 11 กับ 13 หรือ 41 กับ 43
# print(next_twin_prime(2))
# print(next_twin_prime(7))
# print(next_twin_prime(29))
exec(input().strip()) # ตอ้ งมคี าสั่งนี้ ตรงนี้ตอนสง่ ให้Grader ตรวจ