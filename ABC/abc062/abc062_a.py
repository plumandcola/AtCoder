x, y = map(int, input().split())

group = [0, 1, 3, 1, 2, 1, 2, 1, 1, 2, 1, 2, 1]
print("Yes" if group[x] == group[y] else "No")