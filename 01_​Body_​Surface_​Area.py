import math

def mosteller(w,h):
  return (math.sqrt(w*h))/60

def haycock(w,h):
  return 0.024265*(w**0.5378)*(h**0.3964)

def boyd(w,h):
  return 0.0333*(w**(0.6157-(0.0188*math.log(w,10))))*(h**0.3)

weight = float(input())
height = float(input())

print(f'{mosteller(weight,height)}\n{haycock(weight,height)}\n{boyd(weight,height)}')