H, W = map(int, input().split())
C = [list(map(int, input().split())) for _ in range(H)]

s_b = [[0] * (W+1) for _ in range(H+1)]
s_w = [[0] * (W+1) for _ in range(H+1)]
for i in range(H):
    for j in range(W):
        s_b[i+1][j+1] = s_b[i+1][j] + s_b[i][j+1] - s_b[i][j] + C[i][j] * ((i+j) % 2 == 0)
        s_w[i+1][j+1] = s_w[i+1][j] + s_w[i][j+1] - s_w[i][j] + C[i][j] * ((i+j) % 2 == 1)

ans = 0
for u in range(H): #上
    for l in range(W): #左
        for d in range(u+1, H+1): #下
            for r in range(l+1, W+1): #右
                if s_b[d][r] - s_b[u][r] - s_b[d][l] + s_b[u][l] == s_w[d][r] - s_w[u][r] - s_w[d][l] + s_w[u][l]:
                    ans = max(ans, (d - u) * (r - l))

print(ans)