nCr = {}
def c(n: int, r: int) -> int:
    if r == 0 or r == n:
        return 1
    if r == 1:
        return n
    if (n, r) in nCr:
        return nCr[(n, r)]
    nCr[(n, r)] = c(n-1, r) + c(n-1, r-1)
    return nCr[(n, r)]


N, A, B = map(int, input().split())
v = sorted(map(int, input().split()), reverse=True)

print(sum(v[:A]) / A)

if v[0] != v[A-1]:
    n = v.count(v[A-1]) #v[A-1]の個数
    k = A - v.index(v[A-1]) #選ぶ必要のある、v[A-1]の個数
    print(c(n, k))
else:
    ans = 0
    n = v.count(v[A-1]) #v[A-1]の個数
    for k in range(A, min(n, B) + 1):
        ans += c(n, k)
    print(ans)
