W, H, N = map(int, input().split())

l = 0 #左
r = W #右
d = 0 #下
u = H #上

for _ in range(N):
    x, y, a = map(int, input().split())
    if a == 1:
        l = max(l, x)
    elif a == 2:
        r = min(r, x)
    elif a == 3:
        d = max(d, y)
    elif a == 4:
        u = min(u, y)

print(max(0, r - l) * max(0, u - d))