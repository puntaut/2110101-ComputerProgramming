course_path = input()
teachers_path = input()
database_path = input()

course_index = {}
teacher_index = {}

courses_file = open(course_path,'r')
for line in courses_file:
  index,course = line.strip().split(',')
  course_index[index] = course
courses_file.close()

teachers_file = open(teachers_path, 'r')
for line in teachers_file:
  index,teacher = line.strip().split(',')
  teacher_index[index] = teacher
teachers_file.close()

database_file = open(database_path, 'r')
for line in database_file:
  c_index,t_index = line.strip().split(',')
  if (c_index not in course_index) or (t_index not in teacher_index):
    print('record error')
  else:
    print(f'{course_index[c_index]},{teacher_index[t_index]}')