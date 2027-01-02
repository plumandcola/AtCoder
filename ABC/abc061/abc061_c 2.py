N, K = map(int, input().split())

nums = sorted(tuple(map(int, input().split())) for _ in range(N))

s = 0 #これまでの整数の個数
for a, b in nums:
    s += b
    if s >= K:
        print(a)
        break
