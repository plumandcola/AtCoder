from collections import defaultdict

N = int(input())
mod = 1000000007

prime_factors = defaultdict(int)
for n in range(2, N+1):
    for i in range(2, n+1):
        while n % i == 0:
            prime_factors[i] += 1
            n //= i

ans = 1
for p in prime_factors:
    ans = ans * (prime_factors[p] + 1) % mod

print(ans)