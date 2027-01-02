#60点解法
N, L = map(int, input().split())

light = sorted(tuple(map(int, input().split())) for _ in range(N))

dp = [float("inf")] * (L+1)
"""dp[i] := 西端から0メートルの地点とiメートルの地点の間のどの地点も少なくとも1つ以上の蛍光灯に照らされているように蛍光灯を点けるとき、必要な費用の最小値"""
dp[0] = 0
for l, r, c in light:
    for i in range(l+1, r+1):
        dp[i] = min(dp[i], dp[l] + c)

print(dp[L])