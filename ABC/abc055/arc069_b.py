N = int(input())
s = input()

for b in range(4): #1番とN番の動物を決める
    honest = [False] * N
    honest[0] = bool(b & 1)
    honest[-1] = bool((b >> 1) & 1)

    honest[1] = honest[0] ^ (s[0] == 'o') ^ honest[-1]
    
    for i in range(1, N-2):
        honest[i+1] = honest[i] ^ (s[i] == 'o') ^ honest[i-1]

    if honest[-2] ^ (s[-2] == 'o') ^ (honest[-3] != honest[-1]):
        continue
    if honest[-1] ^ (s[-1] == 'o') ^ (honest[-2] != honest[0]):
        continue
    
    for i in range(N):
        print("S" if honest[i] == True else "W", end="")
    print() #改行
    break
else:
    print(-1)
