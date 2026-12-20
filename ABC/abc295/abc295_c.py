from collections import Counter

N = int(input())
A = Counter(map(int, input().split()))

print(sum(v // 2 for v in A.values()))