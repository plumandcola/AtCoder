#300点解法
N = int(input())
a = list(map(int, input().split()))

dp1 = [[-float("inf")] * (N+1) for _ in range(3*N + 1)]
"""dp1[i][j] := a_1〜a_iからj個の要素を選んだ総和の最大値"""
dp1[0][0] = 0
for i in range(3*N):
    dp1[i+1][0] = 0
    for j in range(N, 0, -1):
        dp1[i+1][j] = max(dp1[i+1][j], dp1[i][j], dp1[i][j-1] + a[i])

dp2 = [[float("inf")] * (N+1) for _ in range(3*N + 1)]
"""dp2[i][j] := a_{i+1}〜a_{3*N}からj個の要素を選んだ総和の最小値"""
dp2[3*N][0] = 0
for i in range(3*N, 0, -1):
    dp2[i-1][0] = 0
    for j in range(N, 0, -1):
        dp2[i-1][j] = min(dp2[i-1][j], dp2[i][j], dp2[i][j-1] + a[i-1])

ans = -float("inf")
for i in range(N, 2*N + 1):
    ans = max(ans, dp1[i][N] - dp2[i][N])

print(ans)