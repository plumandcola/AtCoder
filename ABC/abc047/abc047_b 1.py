W, H, N = map(int, input().split())
ans = [[True] * W for _ in range(H)]

for _ in range(N):
    x, y, a = map(int, input().split())
    if a == 1:
        for i in range(H):
            for j in range(x):
                ans[i][j] = False
    elif a == 2:
        for i in range(H):
            for j in range(x, W):
                ans[i][j] = False
    elif a == 3:
        for i in range(y):
            for j in range(W):
                ans[i][j] = False
    elif a == 4:
        for i in range(y, H):
            for j in range(W):
                ans[i][j] = False

print(sum(sum(ans[i]) for i in range(H)))