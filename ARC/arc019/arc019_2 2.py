A = input()

n = len(A)

same = [A[i] == A[n-i-1] for i in range(n)]
s = sum(same)

ans = 25 * n
for i in range(n):
    if i != n-i-1:
        if A[i] != A[n-i-1] and s == n-2:
            ans -= 1
    elif i == n-i-1:
        if s == n:
            ans -= 25

print(ans)