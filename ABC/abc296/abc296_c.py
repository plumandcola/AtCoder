import bisect

N, X = map(int, input().split())
A = sorted(map(int, input().split()))

for i in range(N):
    j = bisect.bisect_left(A, A[i] + X)
    if j < N and A[j] == A[i] + X:
        print("Yes")
        break
else:
    print("No")
