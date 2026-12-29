O = input()
E = input()

for i in range(len(E)):
    print(O[i], end = "")
    print(E[i], end = "")

if len(O) > len(E):
    print(O[-1], end = "")

print() #改行