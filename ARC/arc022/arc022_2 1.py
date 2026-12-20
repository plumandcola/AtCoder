#50点解法
N = int(input())
A = list(map(int, input().split()))

ans = 0
for l in range(N):
    for r in range(l, N):
        for i in range(l, r+1):
            if A[l : r+1].count(A[i]) != 1:
                break
        else:
            ans = max(ans, r - l + 1)

print(ans)