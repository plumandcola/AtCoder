N, T = map(int, input().split())

ans = 0
r = 0 #前の人がシャワーを使ったあとにシャワーが止まる時間
for t in map(int, input().split()):
    ans += t + T - max(t, r)
    r = t + T

print(ans)