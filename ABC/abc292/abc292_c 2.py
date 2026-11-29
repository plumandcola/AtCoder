N = int(input())

count = [0] * N #count[i] := iの約数の個数
for i in range(1, N):
    for j in range(i, N, i):
        count[j] += 1

ans = 0
for i in range(1, N):
    ans += count[i] * count[N-i]

print(ans)