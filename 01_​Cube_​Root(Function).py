def sqrt_n_times(x, n):
 # คืนค่าที่เสมือนการน าค่าใน x มากดปุ่ม  เป็นจ านวน n ครั้ง
  return x**(1/(2**n))

def cube_root(y):
 # คืนค่าประมาณของรากที่สามของ y โดยใชวิธี ้ ที่เสมือนการกดปุ่มด้วยสูตร
 #
 # ข้อแนะน า: เรียกใชฟ้ ังกช์ ัน sqrt_n_times
  x1 = sqrt_n_times(y,2)
  x2 = x1 * sqrt_n_times(x1,2)
  x3 = x2 * sqrt_n_times(x2,4)
  x4 = x3 * sqrt_n_times(x3,8)
  x5 = x4 * sqrt_n_times(x4,16)
  x6 = x5 * sqrt_n_times(x5,32)
  return x6

def main():
 q = float(input())
 print(cube_root(q))

exec(input()) # DON'T remove this line