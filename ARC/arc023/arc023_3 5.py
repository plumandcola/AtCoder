#100点解法
def c(n, r):
    ans = 1
    for i in range(n-r+1, n+1):
        ans = ans * i % mod
    for i in range(1, r+1):
        ans = ans * pow(i, mod - 2, mod) % mod
    return ans


N = int(input())
A = list(map(int, input().split()))
mod = 1000000007

ans = 1
l = 0
while l < N:
    if A[l] != -1:
        l += 1
        continue

    r = l + 1
    while A[r] == -1:
        r += 1
    ans = ans * c(A[r] - A[l-1] + r - l, r - l) % mod

    l = r + 1

print(ans)