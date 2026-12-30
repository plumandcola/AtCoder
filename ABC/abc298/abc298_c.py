N = int(input())
Q = int(input())

boxes = [[] for _ in range(N+1)]
cards = [set() for _ in range(200001)]
for _ in range(Q):
    query = list(map(int, input().split()))
    i = query[1]
    match query[0]:
        case 1:
            j = query[2]
            boxes[j].append(i)
            cards[i].add(j)
        case 2:
            print(*sorted(boxes[i]))
        case 3:
            print(*sorted(cards[i]))
