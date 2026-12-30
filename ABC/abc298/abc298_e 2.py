def solve(s: int, n: int) -> list[int]:
    """はじめ地点sにいて、1〜nの出目が一様ランダムに出るサイコロををi回振ったあとに、はじめて地点jにいる確率 % mod"""
    result = [[0] * (N+1) for _ in range(N+1)]
    result[s][0] = 1
    n_inv = pow(n, mod - 2, mod) #nの逆数 % mod
    for i in range(N):
        for j in range(N):
            for k in range(1, n+1):
                result[min(j+k, N)][i+1] = (result[min(j+k, N)][i+1] + result[j][i] * n_inv) % mod
    return result[N]


N, A, B, P, Q = map(int, input().split())
mod = 998244353

t = solve(A, P)
"""t[i] := 高橋君がサイコロをi回振ったあとにはじめて地点Nにいる確率の累積和"""
for i in range(N):
    t[i+1] = (t[i+1] + t[i]) % mod #累積和をとる

a = solve(B, Q)
"""a[i] := 青木君がサイコロをi回振ったあとにはじめて地点Nにいる確率"""

ans = 0
for i in range(N+1):
    ans = (ans + a[i] * t[i]) % mod
    #青木君がi回で地点Nに着いた場合に、高橋君が勝つ(=高橋君がi回以内に地点Nに着く)確率を足す

print(ans)