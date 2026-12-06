#100点解法
A, B = map(abs, map(int, input().split()))

if A < B:
    print("Ant")
elif B < A:
    print("Bug")
elif A == B:
    print("Draw")
