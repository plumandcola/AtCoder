N = int(input())
T = list(map(int, input().split()))

M = int(input())
s = sum(T)
for _ in range(M):
    P, X = map(int, input().split())
    print(s - T[P-1] + X)
