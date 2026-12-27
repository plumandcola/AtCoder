#50点解法
N = int(input())
A = list(map(int, input().split()))
mod = 1000000007

dp = [[0] * (A[N-1] + 1) for _ in range(N)]
dp[0][A[0]] = 1
for i in range(1, N):
    if A[i] != -1:
        for j in range(A[i] + 1):
            dp[i][A[i]] = (dp[i][A[i]] + dp[i-1][j]) % mod
    else:
        for j in range(A[N-1] + 1):
            for k in range(j+1):
                dp[i][j] = (dp[i][j] + dp[i-1][k]) % mod

print(dp[N-1][A[N-1]])