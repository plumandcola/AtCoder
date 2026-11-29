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

    def size(self, x: int) -> int:
        """要素xが属するグループのサイズ（要素数）を返す"""
        return - self.parents[self.find(x)]


N, M = map(int, input().split())

uf = UnionFind(N)
count = [0] * N #count[i] := 頂点iにつながっている辺の本数
for _ in range(M):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    uf.union(u, v)
    count[u] += 1
    count[v] += 1

for i in range(N):
    if uf.find(i) != i:
        count[uf.find(i)] += count[i] #編の本数を、親に加算する

for i in range(N):
    if uf.find(i) == i and count[i] != 2 * uf.size(i): #連結成分に含まれる頂点の個数と辺の本数が等しくない
        print("No")
        break
else: #すべての親が満たしている
    print("Yes")
