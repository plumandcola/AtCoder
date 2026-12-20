N, M_a, M_b = map(int, input().split())

dp = [[float("inf")] * 401 for _ in range(401)]
dp[0][0] = 0
for _ in range(N):
    a, b, c = map(int, input().split())
    for j in range(400 - a, -1, -1):
        for k in range(400 - b, -1, -1):
            dp[j+a][k+b] = min(dp[j+a][k+b], dp[j][k] + c)

ans = float("inf")
i = 1
while M_a * i <= 400 and M_b * i <= 400:
    ans = min(ans, dp[M_a * i][M_b * i])
    i += 1

print(ans if ans != float("inf") else -1)