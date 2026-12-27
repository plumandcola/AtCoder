#100点解法
R, C, D = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(R)]

ans = 0
for i in range(min(R, D+1)):
    for j in range((i+D) % 2, min(C, D+1-i), 2):
        ans = max(ans, A[i][j])

print(ans)