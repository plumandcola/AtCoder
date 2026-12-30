N = 20

g = [[0] * (N-i+1) for i in range(N+1)]

for s in range(N+1):
    for X in range(s+1):
        Y = s - X

        nums = set()
        for i in range(1, X//2 + 1):
            nums.add(g[X - 2*i][Y + i])
        for i in range(1, Y//2 + 1):
            nums.add(g[X + i][Y - 2*i])

        while g[X][Y] in nums:
            g[X][Y] += 1

for i in range(N+1):
    print("".join(f"{g[i][j]: 3}" for j in range(N-i+1)))
