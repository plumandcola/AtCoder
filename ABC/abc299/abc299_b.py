N, T = map(int, input().split())
C = list(map(int, input().split()))
R = list(map(int, input().split()))

ans = 0
max_T = 0
max_0 = 0
for i in range(N):
    if C[i] == T and R[i] > max_T:
        max_T = R[i]
        ans = i+1
    elif max_T == 0 and C[i] == C[0] and R[i] > max_0: #色がTであるカードが場に1枚も出されないことも確認
        max_0 = R[i]
        ans = i+1

print(ans)