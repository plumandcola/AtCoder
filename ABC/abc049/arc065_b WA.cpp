#include <bits/stdc++.h>
using namespace std;

struct UnionFind {
    vector<int> parent; // 各要素の親要素の番号を格納するリスト、要素が根（ルート）の場合は-(そのグループの要素数)を格納する

    UnionFind(int n) : parent(n, -1) {}

    int find(int x) { // 要素xが属するグループの根を返す
        if (parent[x] < 0) return x; // 根
        return parent[x] = find(parent[x]); // 経路圧縮
    }

    void unite(int x, int y) { // 要素xが属するグループと要素yが属するグループとを併合する
        x = find(x);
        y = find(y);

        if (x == y) return;

        if (parent[x] > parent[y]) swap(x, y);

        parent[x] += parent[y];
        parent[y] = x;
    }

    int size(int x) { // 要素xが属するグループのサイズ（要素数）を返す
        return -parent[find(x)];
    }

    bool same(int x, int y) {// 要素x, yが同じグループに属するかどうかを返す
        return find(x) == find(y);
    }
};

int main() {
    int N, K, L, p, q, r, s;
    cin >> N >> K >> L;

    UnionFind uf1(N);
    for (int i = 0; i < K; i++) {
        cin >> p >> q;
        uf1.unite(p-1, q-1);
    }

    UnionFind uf2(N);
    for (int i = 0; i < L; i++) {
        cin >> r >> s;
        if (uf1.same(r-1, s-1)) {
            uf2.unite(r-1, s-1);
        }
    }

    for (int i = 0; i < N; i++) {
        cout << uf2.size(i) << (i != N-1 ? " " : "\n");
    }
}