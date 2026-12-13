import sys
sys.setrecursionlimit(10000000)


class SegmentTree:
    def __init__(self, A: list[int]):
        self.N = len(A)
        self.n = (self.N - 1).bit_length()
        self.size = 1 << self.n
        self.tree = [0] * (self.size << 1)
        self.tree[self.size : self.size + self.N] = A[:]
        for pos in range(self.size - 1, 0, -1):
            self.tree[pos] = self.tree[pos << 1] + self.tree[pos << 1 | 1]

    def update(self, pos: int, x: int):
        """pos (0 ≤ pos < N)番目の値をxに更新"""
        pos += self.size
        self.tree[pos] = x
        pos >>= 1
        while pos > 0:
            self.tree[pos] = self.tree[pos << 1] + self.tree[pos << 1 | 1]
            pos >>= 1
    
    def query(self, l: int, r: int) -> int:
        """[l, r) (0 ≤ l < N, 1 ≤ r ≤ N)の和を求める"""
        l += self.size
        r += self.size
        value_l = 0
        value_r = 0
        while l != r:
            if l & 1:
                value_l += self.tree[l]
                l += 1
            if r & 1:
                r -= 1
                value_r += self.tree[r]
            l >>= 1
            r >>= 1
        return value_l + value_r


N = int(input())

g = [[] for _ in range(N)]
for i in range(N-1):
    u, v, w = map(int, input().split())
    g[u-1].append((v-1, w, i))
    g[v-1].append((u-1, w, i))


parent = [0] * N
depth = [0] * N
size = [1] * N #部分木の大きさ

#dfs 1回目 部分木の大きさを求め、heacy childを求める
def dfs1(v: int, p: int):
    if len(g[v]) >= 2 and g[v][0][0] == p:
        g[v][0], g[v][-1] = g[v][-1], g[v][0] #vの親はg[v]の2番目以降へ
    for i in range(len(g[v])):
        u = g[v][i][0]
        if u == p: continue
        parent[u] = v
        depth[u] = depth[v] + 1
        dfs1(u, v)
        size[v] += size[u]
        if size[u] > size[g[v][0][0]]:
            g[v][0], g[v][i] = g[v][i], g[v][0] #heavy childを、g[v]の先頭へ

dfs1(0, -1)


head = [0] * N #head[v] := vを通るheavy pathの先頭（最も根側にある頂点）
id = [0] * N #id[v] := 行きがけ順で何番目にvを訪れるか
vertex = [0] * N #vertex[i] := 行きがけ順でi番目に訪れる頂点
W = [0] * N #W[v] := 頂点vとその親をつなぐ辺の重み
edges = [0] * (N-1) #i番目の辺の、子側の頂点

#dfs 2回目
def dfs2(v: int, p: int):
    global k
    for u, w, i in g[v]:
        if u == p: continue
        head[u] = head[v] if u == g[v][0][0] else u #wがvのheavy childならhead[u] = head[v]、そうでないならhead[u] = u
        id[u] = k
        vertex[k] = u
        W[u] = w
        edges[i] = u
        k += 1
        dfs2(u, v)

k = 1
dfs2(0, -1)


st = SegmentTree([W[vertex[i]] for i in range(N)])

Q = int(input())
for _ in range(Q):
    query = list(map(int, input().split()))
    match query[0]:
        case 1:
            i = query[1] - 1
            w = query[2]
            W[edges[i]] = w
            st.update(id[edges[i]], w)
        case 2:
            u = query[1] - 1
            v = query[2] - 1
            ans = 0
            while True:
                if id[u] > id[v]: u, v = v, u

                if head[u] == head[v]: #uはvの先祖、lcaはu
                    ans += st.query(id[u] + 1, id[v] + 1) #LCAであるuは範囲から除く
                    break
                else:
                    ans += st.query(id[head[v]], id[v] + 1)
                    v = parent[head[v]]

            print(ans)
