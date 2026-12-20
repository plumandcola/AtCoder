#10点解法
N = int(input())

x = [0] * N
y = [0] * N
for i in range(N):
    x[i], y[i] = map(int, input().split())

ans = 0
for i in range(-300, 301):
    for j in range(-300, 301):
        for k in range(N):
            if (i - x[k]) ** 2 + (j - y[k]) ** 2 <= x[k] ** 2 + y[k] ** 2:
                ans += 1
                break

print(ans)