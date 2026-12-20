N = int(input())
A = set(map(int, input().split()))

k = len(A)
if k % 2 == 0:
    k -= 1

print(k)