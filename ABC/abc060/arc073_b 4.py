from collections import defaultdict

N, W = map(int, input().split())

dp = defaultdict(int) #dp[w] := 選んだ物の重さの和がw(≤W)の時の価値の総和の最大値
dp[0] = 0
for i in range(N):
    w, v = map(int, input().split())
    for j in sorted(dp, reverse=True):
        if j + w <= W:
            dp[j+w] = max(dp[j+w], dp[j] + v)

print(max(dp.values()))