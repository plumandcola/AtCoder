#30点解法
from collections import Counter

N, K = map(int, input().split())
S = input()

ans = "NO"
for l in range(N-K+1):
    count_l = Counter(S[l : l+K])
    for r in range(l+K, N-K+1):
        count_r = Counter(S[r : r+K])
        if count_l == count_r:
            ans = "YES"

print(ans)