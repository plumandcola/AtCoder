K, S = map(int, input().split())

ans = 0

if K + 1 <= S <= 2*K + 1:
    ans += (3*K - S + 1) * (S - K) // 2
elif S > 2*K + 1:
    ans += (3*K - S + 1) * (3*K - S + 2) // 2

if S <= K - 1:
    ans += (S + 1) * (S + 2) // 2
elif 2*K >= S > K - 1:
    ans += (S + 2) * (2*K - S + 1) // 2

print(ans)