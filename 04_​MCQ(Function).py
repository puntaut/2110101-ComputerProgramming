def grade_mcq(sol, ans):
  # sol0 = ""
  # ans0 = ""
  # for i in range(len(sol)):
  #   if sol[i] != " ":
  #     sol0 += sol[i]
  # for i in range(len(ans)):
  #   if ans[i] != " ":
  #     ans0 += ans[i]
  # n_s = len(sol0)
  # n_a = len(ans0)
  if len(sol) == len(ans) :
    s = 0
    for i in range(len(sol)) :
      if sol[i] == ans[i] :
        s += 1
    return s
  else :
    return -1

exec(input()) # DON'T remove this line