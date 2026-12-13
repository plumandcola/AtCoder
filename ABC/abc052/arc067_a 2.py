from collections import defaultdict

N = int(input())
mod = 1000000007

prime_factors = defaultdict(int)
for n in range(2, N+1):
    m = n
    i = 2
    while i * i <= n:
        while m % i == 0:
            prime_factors[i] += 1
            m //= i
        i += 1
    if m != 1:
        prime_factors[m] += 1

ans = 1
for p in prime_factors:
    ans = ans * (prime_factors[p] + 1) % mod

print(ans)