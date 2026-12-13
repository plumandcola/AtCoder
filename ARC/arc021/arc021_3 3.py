#40点解法
K = int(input())
N = int(input())

A = [0] * N
D = [0] * N
for i in range(N):
    A[i], D[i] = map(int, input().split())

ans = 0
for _ in range(K):
    i = min(range(N), key = lambda i: A[i])
    ans += A[i]
    A[i] += D[i]

print(ans)