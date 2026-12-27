X = int(input())

s = 0
i = 1
while True:
    s += i
    if s >= X:
        print(i)
        break
    i += 1
