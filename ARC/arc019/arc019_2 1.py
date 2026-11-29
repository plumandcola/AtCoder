A = input()

n = len(A)
not_pair = sum(A[i] != A[n-i-1] for i in range(n))

if not_pair == 0:
    if n % 2 == 0: #どの文字をどう置き換えても回文にならない
        print(25 * n)
    else: #真ん中の文字は置き換えると回文
        print(25 * n - 25)
elif not_pair == 2: #ペアになっていない2箇所を、回文になるように置き換える2通りは除外
    print(25 * n - 2)
else: #どの文字をどう置き換えても回文にならない
    print(25 * n)
