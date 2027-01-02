N = int(input())
S = input()

ans = -1
for i in range(N):
    if S[i] == '-':
        l = i-1
        while l >= 0 and S[l] == 'o':
            l -= 1
        if i-l > 1:
            ans = max(ans, i-l-1)

        r = i+1
        while r < N and S[r] == 'o':
            r += 1
        if r-i > 1:
            ans = max(ans, r-i-1)

print(ans)