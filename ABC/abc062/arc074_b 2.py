#500点解法
import heapq

N = int(input())
a = list(map(int, input().split()))

dp1 = [-float("inf")] * (N+1)
"""dp1[i] := a_1〜a_{i + N}からN個の要素を選んだ総和の最大値"""
q = a[:N] #優先度付きキュー
heapq.heapify(q)
s = sum(q)
dp1[0] = s
for i in range(N):
    s += a[i+N]
    s -= heapq.heappushpop(q, a[i+N]) #最小値を取り出して和から引く
    dp1[i+1] = s

dp2 = [float("inf")] * (N+1)
"""dp2[i] := a_{i + N}〜a_{3*N}からN個の要素を選んだ総和の最小値 × (-1)"""
q = [-a[i] for i in range(2*N, 3*N)] #最大値を取り出したいので、符号反転
heapq.heapify(q)
s = sum(q) #どうせ最小値を引くので、格納する時からマイナスにする
dp2[N] = s
for i in range(N):
    s -= a[2*N - i - 1]
    s -= heapq.heappushpop(q, -a[2*N - i - 1]) #最大値を取り出して和から引く(符号が反転していることに注意)
    dp2[N-i-1] = s

print(max(dp1[i] + dp2[i] for i in range(N+1)))