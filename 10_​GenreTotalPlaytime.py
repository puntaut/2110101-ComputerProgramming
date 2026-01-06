n = int(input())
genre2duration = {}
for i in range(n):
  song,artist,genre,duration = input().split(', ')
  m = int(duration.split(':')[0])
  s = int(duration.split(':')[1])
  t = (60 * m) + s
  if genre not in genre2duration:
    genre2duration[genre] = t
  else:
    genre2duration[genre] += t
l = sorted(genre2duration.items(), key = lambda x: x[1], reverse = True)[:3:]
for genre,duration in l:
  m = str(duration//60)
  s = duration%60
  print(f'{genre} --> {m}:{s:02}')