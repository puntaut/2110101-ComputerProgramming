d,m,y = input().split('/')
months = [
  "January",
  "February",
  "March",
  "April",
  "May",
  "June",
  "July",
  "August",
  "September",
  "October",
  "November",
  "December"
]
print(f'{months[int(m)-1]} {d}, {y}')