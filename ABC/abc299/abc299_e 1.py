from collections import deque

N, M = map(int, input().split())

g = [[] for _ in range(N)]
for _ in range(M):
    u, v = map(int, input().split())
    g[u-1].append(v-1)
    g[v-1].append(u-1)

K = int(input())
p = [0] * K
d = [0] * K
D = [[-1] * N for _ in range(K)]
"""D[i][j] := 頂点p[i]と頂点jの距離"""
S = ['1'] * N #最初はすべての頂点を黒で塗っておく
for i in range(K):
    p[i], d[i] = map(int, input().split())
    p[i] -= 1
    q = deque([p[i]]) #bfs
    D[i][p[i]] = 0
    while q:
        v = q.popleft()
        if D[i][v] < d[i]: #頂点p[i]との距離がd[i]未満の頂点は白で塗られていなければならない
            S[v] = '0'
        
        for u in g[v]:
            if D[i][u] == -1:
                D[i][u] = D[i][v] + 1
                q.append(u)

for i in range(K):
    flag = False #頂点p[i]から距離d[i]の頂点の中に、黒で塗られたものがあるかどうか
    for j in range(N):
        if D[i][j] == d[i] and S[j] == '1':
            flag = True

    if flag == False: #頂点p[i]から距離d[i]の頂点がすべて白で塗られている
        print("No")
        break
else: #2つ目の条件を満たしている
    print("Yes")
    print("".join(S))
