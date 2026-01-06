def choose(stu1, stu2):
  # stu1 และ stu2 เป็นลิสต์[ ID, GPAX, compprog, cal1, cal2 ]
  id1 = [stu1[0]]
  id2 = [stu2[0]]
  if ((stu1[2]>"A") or (stu1[3]>"C") or (stu1[4]>"C")) and ((stu2[2]>"A") or (stu2[3]>"C") or (stu2[4]>"C")):
    return []
  elif (not((stu1[2]>"A") or (stu1[3]>"C") or (stu1[4]>"C"))) and ((stu2[2]>"A") or (stu2[3]>"C") or (stu2[4]>"C")):
    return id1
  elif ((stu1[2]>"A") or (stu1[3]>"C") or (stu1[4]>"C")) and (not((stu2[2]>"A") or (stu2[3]>"C") or (stu2[4]>"C"))):
    return id2
  else:
    if stu1[1] > stu2[1] :
      return id1
    elif stu1[1] < stu2[1] :
      return id2
    else :
      if stu1[3::] < stu2[3::] :
        return id1
      elif stu1[3::] > stu2[3::] :
        return id2
      else :
        return id1 + id2
exec(input()) # DON'T remove this line