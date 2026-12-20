N, M = map(int, input().split())
A = [input() for _ in range(N)]
B = [input() for _ in range(M)]

ans = "No"
for i in range(N-M+1):
    for j in range(N-M+1):
        if [A[k][j:j+M] for k in range(i, i+M)] == B:
            ans = "Yes"

print(ans)