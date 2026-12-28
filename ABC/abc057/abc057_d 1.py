def c(n: int, k: int) -> int:
    return factorial[n] // factorial[k] // factorial[n-k]


N, A, B = map(int, input().split())
v = sorted(map(int, input().split()), reverse=True)

print(sum(v[:A]) / A)

factorial = [1] * (N+1)
for i in range(1, N+1):
    factorial[i] = factorial[i-1] * i

if v[0] != v[A-1]:
    n = v.count(v[A-1]) #v[A-1]の個数
    k = A - v.index(v[A-1]) #選ぶ必要のある、v[A-1]の個数
    print(c(n, k))
else:
    ans = 0
    n = v.count(v[A-1]) #v[A-1]の個数
    for k in range(A, min(n, B) + 1): #v[A-1]をk個選ぶ場合
        ans += c(n, k)
    print(ans)
