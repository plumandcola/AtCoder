N, Q = map(int, input().split())

count = [0] * N
for _ in range(Q):
    c, x = map(int, input().split())
    match c:
        case 1:
            count[x-1] += 1
        case 2:
            count[x-1] += 2
        case 3:
            print("Yes" if count[x-1] >= 2 else "No")
