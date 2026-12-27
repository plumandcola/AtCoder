N, M = map(int, input().split())

X = float("inf")
for a in range(1, N+1):
    #a>bである(a, b)の組み合わせは、aとbをswapしたものをすでに調べているはず、よってa≤bとしてよい
    if a * a > X: #a≤bとしているので、a*a > Xならばa*b ≥ a*a > X → 調べる必要がない
        break

    b = (M + a - 1) // a #ceil(M/a)
    if b <= N:
        X = min(X, a * b)

print(X if X != float("inf") else -1)