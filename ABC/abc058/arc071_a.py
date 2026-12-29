from collections import Counter

n = int(input())

S = [Counter(input()) for _ in range(n)]
for i in range(26):
    c = chr(ord('a') + i)
    print(c * min(S[j][c] for j in range(n)), end="")

print() #改行