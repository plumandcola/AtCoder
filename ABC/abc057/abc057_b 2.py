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
    print(min(range(M), key = lambda j: (abs(a[i] - c[j]) + abs(b[i] - d[j]), j)) + 1)
