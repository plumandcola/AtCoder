N = int(input())
mod = 1000000007

ans = 1
for i in range(2, N+1):
    ans = ans * i % mod

print(ans)