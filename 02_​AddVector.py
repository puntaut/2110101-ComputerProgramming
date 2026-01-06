u = (input()[1:-1:1]).split(", ")
v = (input()[1:-1:1]).split(", ")
u1 = [float(u[0]), float(u[1]), float(u[2])]
v1 = [float(v[0]), float(v[1]), float(v[2])]
x = [(u1[0] + v1[0]), (u1[1] + v1[1]), (u1[2] + v1[2])]
print(u1, "+", v1, "=", x)