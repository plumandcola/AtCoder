from collections import defaultdict

N = int(input())
mod = 1000000007

spf = list(range(N+1)) #spf = smallest prime factor = 最小素因数
p = 2
while p * p <= N:
    for i in range(p * p, N+1, p):
        spf[i] = min(spf[i], p)
    p += 1

prime_factors = defaultdict(int)
for n in range(2, N+1):
    m = n
    while m != 1:
        prime_factors[spf[m]] += 1
        m //= spf[m]

ans = 1
for p in prime_factors:
    ans = ans * (prime_factors[p] + 1) % mod

print(ans)