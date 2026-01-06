import numpy as np

def toCelsius( f ):
  c = ((f-32)/9)*5
  return c
print(toCelsius(np.array([32,212]))) 

def BMI( wh ):
  bmi = (wh[:,0])/((wh[:,1]/100)**2)
  return bmi
print(BMI(np.array([[60,170],[50,160],[65,175]])))

def distanceTo( p, Points ):
  d = (np.sum((Points - p)**2, axis = 1))
  d = d**(1/2)
  return d
print(distanceTo([0,0],np.array([[3,0],[0,4],[3,4]])))

# exec(input().strip()) # ตอ้ งมคี าสั่งนี้ ตรงนี้ตอนสง่ ให้Grader ตรวจ