K, S = map(int, input().split())

ans = 0
for Z in range(min(S-K, K+1)):
    ans += max(0, 2*K - S + Z + 1)
for Z in range(max(0, S-K), K+1):
    ans += max(0, S - Z + 1)

print(ans)