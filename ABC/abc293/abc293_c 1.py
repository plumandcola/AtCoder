H, W = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]

def dfs(i: int, j: int, visited: list[int]):
    if A[i][j] in visited:
        return 0

    if i == H-1 and j == W-1:
        return 1

    result = 0
    visited.append(A[i][j])
    if j+1 < W:
        result += dfs(i, j+1, visited)
    if i+1 < H:
        result += dfs(i+1, j, visited)
    visited.pop()
    return result

print(dfs(0, 0, []))