#include <bits/stdc++.h>
using namespace std;

int dfs(int v, vector<bool> visited, const vector<vector<int>>& g) {
    if (find(visited.begin(), visited.end(), false) == visited.end()) {
        return 1;
    }

    int ans = 0;
    for (int u : g[v]) {
        if (visited[u] == false) {
            visited[u] = true;
            ans += dfs(u, visited, g);
            visited[u] = false;
        }
    }

    return ans;
}

int main() {
    int N, M, a, b;
    cin >> N >> M;

    vector<vector<int>> g(N);
    for (int i = 0; i < M; i++) {
        cin >> a >> b;
        g[a-1].push_back(b-1);
        g[b-1].push_back(a-1);
    }

    vector<bool> visited(N, false);
    visited[0] = true;
    cout << dfs(0, visited, g) << endl;
}