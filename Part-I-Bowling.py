score = input()
n = len(score)
bonus_dict = {k: 0 for k in range(n)}
round_score_dict = {}
round_in_frame_dict = {}
frame_score_dict = {}
frame = 0
is_count_frame = False
for i in range(n):
  if frame < 9:
    if score[i] == 'X':
      round_score_dict[i] = 10
      bonus_dict[i+1] += 1
      bonus_dict[i+2] += 1
      round_in_frame_dict[frame] = [i,i+1,i+2]
      frame += 1
    elif is_count_frame:
      if score[i] == '/':
        round_score_dict[i] = 10-int(score[i-1])
        bonus_dict[i+1] += 1
        round_in_frame_dict[frame] = [i-1,i,i+1]
      else:
        round_score_dict[i] = int(score[i])
        round_in_frame_dict[frame] = [i-1,i]
      frame += 1
      is_count_frame = False
    else:
      round_score_dict[i] = int(score[i])
      is_count_frame = True
  else:
    if score[i] == 'X':
      round_score_dict[i] = 10
      if score[i+1] == 'X':
        round_score_dict[i+1] = 10
        if score[i+2] == 'X':
          round_score_dict[i+2] = 10
        else:
          round_score_dict[i+2] = int(score[i+2])
        
      else:
        round_score_dict[i+1] = int(score[i+1])
        if score[i+2] == '/':
          round_score_dict[i+2] = 10-int(score[i+1])
        else:
          round_score_dict[i+2] = int(score[i+2])
      round_in_frame_dict[frame] = [i,i+1,i+2]
      break
    else:
      round_score_dict[i] = int(score[i])
      if score[i+1] == '/':
        round_score_dict[i+1] = 10-int(score[i])
        if score[i+2] == 'X':
          round_score_dict[i+2] = 10
        else:
          round_score_dict[i+2] = int(score[i+2])
        round_in_frame_dict[frame] = [i,i+1,i+2]
        break
      else:
        round_score_dict[i+1] = int(score[i+1])
        round_in_frame_dict[frame] = [i,i+1]
        break
final_score = 0
for i in range(n):
  final_score += round_score_dict[i]+round_score_dict[i]*bonus_dict[i]
for frame in range(len(round_in_frame_dict)):
  s = 0
  for e in round_in_frame_dict[frame]:
    s += round_score_dict[e]
  frame_score_dict[frame] = s
mode = int(input())
if 1 <= mode <= 10:
  print(frame_score_dict[mode-1])
else:
  print(final_score)
# for i in range(len(frame_score_dict)):
#   print('frame', (i+1), frame_score_dict[i])

# print('round_score_dict -->', round_score_dict)
# print('bonus_dict -->', bonus_dict)
# print('final_score -->', final_score)
# print(round_in_frame_dict)
# print(frame_score_dict)

