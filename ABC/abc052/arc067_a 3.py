N = int(input())
mod = 1000000007

ans = 1
is_prime = [True] * (N+1)
is_prime[0] = False
is_prime[1] = False
for p in range(2, N+1):
    if is_prime[p]:
        for n in range(p*p, N+1, p):
            is_prime[n] = False
        
        count = 0
        n = N
        while n: #p, p^2, p^3, ...の倍数の個数を足していく
            count += n // p
            n //= p
        
        ans = ans * (count + 1) % mod

print(ans)