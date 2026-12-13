N = int(input())

ans = []
for A in map(int, input().split()):
    if A % 2 == 0:
        ans.append(A)

print(*ans)