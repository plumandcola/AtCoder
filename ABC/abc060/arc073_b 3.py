from collections import defaultdict

N, W = map(int, input().split())

dp = [defaultdict(int) for _ in range(N+1)] #dp[i][w] := i個目の物までで、選んだ物の重さの和がw(≤W)の時の価値の総和の最大値
dp[0][0] = 0
for i in range(N):
    w, v = map(int, input().split())
    for j in dp[i]:
        dp[i+1][j] = max(dp[i+1][j], dp[i][j])
        if j + w <= W:
            dp[i+1][j+w] = max(dp[i+1][j+w], dp[i][j] + v)

print(max(dp[N].values()))