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
    
    def group_count(self):
        """グループの数を返す"""
        return sum(i < 0 for i in self.parents)


N, M = map(int, input().split())

uf = UnionFind(N)
for _ in range(M):
    A, B, C, D = input().split()
    uf.union(int(A) - 1, int(C) - 1)

num = uf.group_count()
X = M - (N - num)
Y = num - X
print(X, Y)