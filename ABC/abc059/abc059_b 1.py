A = input()
n = len(A)

B = input()
m = len(B)

if n > m: #Aの桁数の方が多い場合
    print("GREATER")
elif n < m: #Bの桁数の方が多い場合
    print("LESS")
else: #桁数が同じ場合
    for i in range(n):
        if int(A[i]) > int(B[i]): #上からi桁目でAの数字の方が大きい場合
            print("GREATER")
            break
        elif int(A[i]) < int(B[i]): #上からi桁目でBの数字の方が大きい場合
            print("LESS")
            break
    else: #桁数も同じで全ての数字が同じだった場合
        print("EQUAL")
