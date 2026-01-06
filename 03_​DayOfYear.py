d = int(input())
m = int(input())
y = int(input())
def day_of_year(d, m, y):
  # d, m, y เป็นจ ำนวนเต็มเก็บเลขวัน เลขเดือน และเลขปี พ.ศ. ตำมล ำดับ
  # คืน เลขวันที่ของปี ของวันเดือนปีที่ได้รับ
  m1 = [1, 3, 5, 7, 8, 10, 12]
  m2 = [4, 6, 9, 11]
  m3 = [2]
  c = y - 543
  if c % 4 == 0 :
    if c % 100 == 0 :
      if c % 400 == 0 :
        n1 = len(list(filter(lambda x : x < m, m1)))
        n2 = len(list(filter(lambda x : x < m, m2)))
        n3 = len(list(filter(lambda x : x < m, m3)))
        return (31 * n1) + (30 * n2) + (29 * n3) + d
      n1 = len(list(filter(lambda x : x < m, m1)))
      n2 = len(list(filter(lambda x : x < m, m2)))
      n3 = len(list(filter(lambda x : x < m, m3)))
      return (31 * n1) + (30 * n2) + (28 * n3) + d
    n1 = len(list(filter(lambda x : x < m, m1)))
    n2 = len(list(filter(lambda x : x < m, m2)))
    n3 = len(list(filter(lambda x : x < m, m3)))
    return (31 * n1) + (30 * n2) + (29 * n3) + d
  else :
    n1 = len(list(filter(lambda x : x < m, m1)))
    n2 = len(list(filter(lambda x : x < m, m2)))
    n3 = len(list(filter(lambda x : x < m, m3)))
    return (31 * n1) + (30 * n2) + (28 * n3) + d
print(day_of_year(d, m, y)) # DON'T remove this line