N, A, B = map(int, input().split())
v = sorted(map(int, input().split()), reverse=True)

print(sum(v[:A]) / A)

c = [[] for _ in range(N+1)]
for i in range(N+1):
    c[i].append(1)
    for j in range(1, i):
        c[i].append(c[i-1][j-1] + c[i-1][j])
    c[i].append(1)

if v[0] != v[A-1]:
    n = v.count(v[A-1]) #v[A-1]の個数
    k = A - v.index(v[A-1]) #選ぶ必要のある、v[A-1]の個数
    print(c[n][k])
else:
    ans = 0
    n = v.count(v[A-1]) #v[A-1]の個数
    for k in range(A, min(n, B) + 1):
        ans += c[n][k]
    print(ans)
