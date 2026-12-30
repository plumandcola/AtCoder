from collections import deque

ans = 1
S = deque([1])
Q = int(input())
mod = 998244353
for _ in range(Q):
    query = list(map(int, input().split()))
    match query[0]:
        case 1:
            x = query[1]
            S.append(x)
            ans = (ans * 10 + x) % mod
        case 2:
            x = S.popleft()
            ans = (ans - x * pow(10, len(S), mod)) % mod
        case 3:
            print(ans)
