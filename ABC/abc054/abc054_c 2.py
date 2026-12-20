import itertools

N, M = map(int, input().split())

g = [[0] * N for _ in range(N)]
for _ in range(M):
    a, b = map(int, input().split())
    g[a-1][b-1] = 1
    g[b-1][a-1] = 1

ans = 0
for p in itertools.permutations(range(N)):
    if p[0] != 0: continue
    
    for i in range(N-1):
        if g[p[i]][p[i+1]] == 0:
            break
    else:
        ans += 1

print(ans)