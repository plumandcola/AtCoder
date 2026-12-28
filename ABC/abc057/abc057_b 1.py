N, M = map(int, input().split())

a = [0] * N
b = [0] * N
for i in range(N):
    a[i], b[i] = map(int, input().split())

c = [0] * M
d = [0] * M
for j in range(M):
    c[j], d[j] = map(int, input().split())

for i in range(N):
    min_dist = float("inf")
    for j in range(M):
        dist = abs(a[i] - c[j]) + abs(b[i] - d[j])
        if dist < min_dist:
            ans = j
            min_dist = dist
    print(ans + 1)
