def count_divisors(n: int) -> int:
    result = 0
    i = 1
    while i * i <= n:
        if n % i == 0:
            result += 1
            if i * i != n: #n//iがiでなければ(=約数がダブっていなければ)
                result += 1
        i += 1
    return result


N = int(input())

ans = 0
for i in range(1, N):
    ans += count_divisors(i) * count_divisors(N-i)

print(ans)