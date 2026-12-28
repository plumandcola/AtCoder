A, B = map(int, input().split())

ans = 0
while B != 0:
    ans += A // B
    A, B = B, A%B

print(ans - 1)