K, S = map(int, input().split())

ans = 0
for Z in range(K+1):
    ans += max(0, min(S - Z + 1, 2*K - S + Z + 1))

print(ans)