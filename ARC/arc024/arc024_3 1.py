#15点解法
import itertools

N, K = map(int, input().split())
S = input()

ans = "NO"
for l in range(N-K+1):
    for r in range(l+K, N-K+1):
        for p in itertools.permutations(S[r : r+K]):
            if "".join(p) == S[l : l+K]:
                ans = "YES"

print(ans)