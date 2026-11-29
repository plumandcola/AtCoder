class UnionFind:
    def __init__(self, n: int):
        self.n = n
        self.parents = [-1] * n
        """各要素の親要素の番号を格納するリスト、要素が根（ルート）の場合は-(そのグループの要素数)を格納する"""
    
    def find(self, x: int) -> int:
        """要素xが属するグループの根を返す"""
        if self.parents[x] < 0: #根
            return x
        else:
            self.parents[x] = self.find(self.parents[x]) #経路圧縮
            return self.parents[x]

    def union(self, x: int, y: int):
        """要素xが属するグループと要素yが属するグループとを併合する"""
        x = self.find(x)
        y = self.find(y)
        
        if x == y:
            return
        
        if self.parents[x] > self.parents[y]:
            x, y = y, x
        
        self.parents[x] += self.parents[y]
        self.parents[y] = x

    def same(self, x: int, y: int) -> bool:
        """要素x, yが同じグループに属するかどうかを返す"""
        return self.find(x) == self.find(y)


N, M = map(int, input().split())

uf = UnionFind(N+1) #サイクルができた連結成分は超頂点Nにつなげる
for _ in range(M):
    u, v = map(int, input().split())
    u -= 1
    v -= 1

    if not uf.same(u, v):
        uf.union(u, v)
    else: #サイクルができた連結成分は超頂点Nにつなげる
        uf.union(u, N)

if N != M:
    print("No")
else:
    for i in range(N):
        if not uf.same(i, N):
            print("No")
            break
    else:
        print("Yes")
