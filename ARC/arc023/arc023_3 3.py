#80点解法
N = int(input())
A = list(map(int, input().split()))
mod = 1000000007

c = [[] for _ in range(A[N-1] + N)]
for i in range(A[N-1] + N):
    c[i].append(1)
    for j in range(1, i):
        c[i].append((c[i-1][j-1] + c[i-1][j]) % mod)
    c[i].append(1)

ans = 1
l = 0
while l < N:
    if A[l] != -1:
        l += 1
        continue

    r = l + 1
    while A[r] == -1:
        r += 1
    ans = ans * c[A[r] - A[l-1] + r - l][r - l] % mod

    l = r + 1

print(ans)