a = input()
b = input()

n = max(len(a),int(b))

print(str((10**n)+int(a))[-n::])