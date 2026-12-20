N = int(input())
for W in input().split():
    if W in ("and", "not", "that", "the", "you"):
        print("Yes")
        break
else:
    print("No")
