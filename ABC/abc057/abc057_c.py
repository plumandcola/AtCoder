def calc_digit(n: int) -> int:
    count = 0
    while n:
        n //= 10
        count += 1
    return count

def F(A: int, B: int) -> int:
    return max(calc_digit(A), calc_digit(B))


N = int(input())

ans = 11
i = 1
while i * i <= N:
    if N % i == 0:
        ans = min(ans, F(i, N//i))
    i += 1

print(ans)