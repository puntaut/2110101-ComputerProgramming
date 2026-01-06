queue_list = []
called_list = []
finished_list = []

time = 1
def operation(prompt):
  global time
  global queue_list
  global calling_list
  global finished_list
  if prompt[0] == 'reset':
    # print('reset')
    reset_time = int(prompt[1])
    queue_list = []
    time = reset_time
  elif prompt[0] == 'new':
    queue = time
    start_time = int(prompt[1])
    print('ticket', queue)
    queue_list.append([queue,start_time])
    time += 1
  elif prompt[0] == 'next':
    print('call', queue_list[0][0])
    if len(called_list) == 1:
      called_list[0] = queue_list.pop(0)
    else:
      called_list.append(queue_list.pop(0))
  elif prompt[0] == 'order':
    queue,start_time = called_list.pop(0)
    finish_time = int(prompt[1])
    waiting_time = finish_time-start_time
    finished_list.append([queue,waiting_time])
    print('qtime', queue, waiting_time)
  elif prompt[0] == 'avg_qtime':
    s = 0
    for queue,waiting_time in finished_list:
      n = len(finished_list)
      s += waiting_time
    avg = s/n
    print('avg_qtime', avg)

n = int(input())
prompt_list = []
for i in range(n):
  # print(i)
  prompt = input().split()
  prompt_list.append(prompt)
for prompt in prompt_list:
  operation(prompt)