Q = int(input())
mod = 998244353

pow_10 = [1] * (Q+1) #pow_10[i] := 10^i % mod
for i in range(Q):
    pow_10[i+1] = pow_10[i] * 10 % mod

ans = 1
S = [1]
l = 0 #先頭からのズレ(今までのクエリ2の個数)
for _ in range(Q):
    query = list(map(int, input().split()))
    match query[0]:
        case 1:
            x = query[1]
            S.append(x)
            ans = (ans * 10 + x) % mod
        case 2:
            x = S[l]
            l += 1
            ans = (ans - x * pow_10[len(S) - l]) % mod
        case 3:
            print(ans)
