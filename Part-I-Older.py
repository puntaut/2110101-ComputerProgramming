person1 = input().split()
person2 = input().split()

month2num = {\
  'January': 1,\
  'February': 2,\
  'March': 3,\
  'April': 4,\
  'May': 5,\
  'June': 6,\
  'July': 7,\
  'August': 8,\
  'September': 9,\
  'October': 10,\
  'November': 11,\
  'December': 12\
}

def birthday4sort(l):
  x = [l[3], month2num[l[1]], int(l[2][:-1:])]
  return x

if birthday4sort(person1) < birthday4sort(person2):
  print(person1[0])
elif birthday4sort(person1) > birthday4sort(person2):
  print(person2[0])
else:
  print(person1[0],person2[0])