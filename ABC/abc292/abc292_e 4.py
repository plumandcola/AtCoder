N, M = map(int, input().split())

trans = [1 << i for i in range(N)] #trans[i] := 頂点iから到達できる頂点を表すビット列
for _ in range(M):
    u, v = map(int, input().split())
    trans[u-1] |= 1 << (v-1)

#ワーシャルフロイド法の応用
for j in range(N):
    for i in range(N):
        if (trans[i] >> j) & 1: #頂点iから頂点jに到達できるなら
            trans[i] |= trans[j]

print(sum(trans[i].bit_count() for i in range(N)) - M - N) #元々存在する辺と、自分自身への辺を除く