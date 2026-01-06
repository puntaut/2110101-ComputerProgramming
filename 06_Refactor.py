mname = [ "Jan","Feb","Mar","Apr",\
          "May","Jun","Jul","Aug",\
          "Sep","Oct","Nov","Dec" ]
zodiac_signs = [ "Aries", "Taurus", "Gemini", "Cancer",\
                 "Leo", "Virgo", "Libra", "Scorpio",\
                 "Sagittarius", "Capricorn", "Aquarius", "Pisces"]
month_31 = [1,3,5,7,8,10,12]
month_30 = [4,6,9,11]

# date1 = input().split()
# d1 = int(date1[0])
# m1 = mname.index(date1[1][:3]) + 1
# y1 = int(date1[2])

def read_date(): # อ่านวันเดือนปีคั่นด้วยช่องว่าง เดือนเป็นชื่อเดือน คืนลิสต์ เลขวัน เดือน ปี
  global mname
  x = input().split()

  date = int(x[0])
  month = int(mname.index(x[1][:3:])+1)
  year = int(x[2])
  return [date,month,year]

def zodiac(d,m): # คืนชื่อราศีของวัน d เดือน m
  global zodiac_signs
  if m == 1 or m == 2:
    if d <= 20:
      return zodiac_signs[(m+8)%12]
    else:
      return zodiac_signs[(m+9)%12]
  else:
    if d <= 21:
      return zodiac_signs[(m+8)%12]
    else:
      return zodiac_signs[(m+9)%12]

def days_in_feb(y): # คืนจำนวนวันของเดือนกุมภาพันธ์ในปี y
  if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0:
    return 29
  else:
    return 28

def days_in_month(m,y): # คืนจำนวนวันของเดือน m ในปี y
  global month_31
  global month_30
  if m in month_31:
    return 31
  elif m in month_30:
    return 30
  else:
    return days_in_feb(y)

def days_in_between(d1,m1,y1,d2,m2,y2):
  t1 = [y1,m1,d1]
  t2 = [y2,m2,d2]
  if t1 == t2:
    return 0
  elif t1[:2:] == t2[:2:]:
    return d2-d1
  else:
    s = 0
    # s = -1 # need to use this if you want PPPPPPPPPPPPPPP
    if y1 == y2:
      # y = y1 = y2
      for m in range(m1+1,m2):
        s += days_in_month(m,y1)
      s += (days_in_month(m1,y1)-d1) + d2
      return s
    else:
      # days in year
      for y in range(y1+1,y2):
        s += 337 + days_in_feb(y)
      # days in month
      for m in range(m1+1,13):
        s += days_in_month(m,y1)
      for m in range(1,m2):
        s += days_in_month(m,y2)
      # days in exact month
      s += (days_in_month(m1,y1)-d1) + d2
      return s

#  # คืนจำนวนวันตั้งแต่วันเดือนปีd1,m1,y1 ถึง d2,m2,y2
def main() :
  d1,m1,y1 = read_date()
  d2,m2,y2 = read_date()
  print(zodiac(d1,m1),zodiac(d2,m2))
  print(days_in_between(d1,m1,y1,d2,m2,y2))
# exec(input().strip()) # ต้องมีบรรทัดนี้เมื่อส่งไป grader