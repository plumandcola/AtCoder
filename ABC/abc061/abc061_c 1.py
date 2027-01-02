N, K = map(int, input().split())

count = [0] * 100001
for _ in range(N):
    a, b = map(int, input().split())
    count[a] += b

n = 0
s = 0 #nまでの整数の個数
while s < K:
    n += 1
    s += count[n]

print(n)