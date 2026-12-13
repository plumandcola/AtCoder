H, W = map(int, input().split())

for _ in range(H):
    for A in map(int, input().split()):
        if A == 0:
            print('.', end="")
        else:
            print(chr(ord('A') + A - 1), end="")
    print() #改行
