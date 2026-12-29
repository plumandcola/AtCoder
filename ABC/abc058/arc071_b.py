n, m = map(int, input().split())
x = list(map(int, input().split()))
y = list(map(int, input().split()))
mod = 1000000007

s_x = 0
for i in range(n):
    s_x = (s_x + x[i] * (2*i - n + 1)) % mod

s_y = 0
for i in range(m):
    s_y = (s_y + y[i] * (2*i - m + 1)) % mod

print(s_x * s_y % mod)