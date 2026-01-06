s = input()
s1 = s[3::7]
s2 = s[7::5]
x0 = (int(s1) + int(s2) + 10000)
x1 = str(x0+100000)[-4:-1:1]
x2 = (int(x1[0]) + int(x1[1]) + int(x1[2]))%10
a = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
answer = x1 + a[x2]
print(answer)