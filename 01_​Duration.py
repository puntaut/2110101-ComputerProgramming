h1 = int(input())
m1 = int(input())
s1 = int(input())
h2 = int(input())
m2 = int(input())
s2 = int(input())
t1 = h1*60*60 + m1*60 + s1
t2 = h2*60*60 + m2*60 + s2
epsilon = 1e-10

# dt = t2 - t1
dt = (t2 - t1) + ((24* 60*60) * int(round(-abs(t2-t1)+(t2-t1))/((2*(t2-t1))+epsilon)) )# [sec]
# print(((abs(t2-t1)+(t2-t1))//(2*(t2-t1))))
# print((abs(t2-t1)-(t2-t1))//(2*(t2-t1)))
dh = dt // (60*60) # [hour]
dt -= dh * 60*60 # remainfromhour [sec]

dm = dt // 60 # [min]
dt -= dm*60 # remainfrommin [sec]

ds = dt # [sec]
print(str(dh)+":"+str(dm)+":"+str(ds))