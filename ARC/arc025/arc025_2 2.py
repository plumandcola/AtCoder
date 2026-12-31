H, W = map(int, input().split())
C = [list(map(int, input().split())) for _ in range(H)]

s = [[0] * (W+1) for _ in range(H+1)]
for i in range(H):
    for j in range(W):
        if (i+j) % 2 == 1:
            C[i][j] *= -1
        s[i+1][j+1] = s[i+1][j] + s[i][j+1] - s[i][j] + C[i][j]

ans = 0
for u in range(H): #上
    for l in range(W): #左
        for d in range(u+1, H+1): #下
            for r in range(l+1, W+1): #右
                if s[d][r] - s[u][r] - s[d][l] + s[u][l] == 0:
                    ans = max(ans, (d - u) * (r - l))

print(ans)