#include <bits/stdc++.h>
using namespace std;

int main() {
    int N, M, a, b;
    cin >> N >> M;

    vector<vector<int>> g(N, vector<int>(N, 0));
    for (int i = 0; i < M; i++) {
        cin >> a >> b;
        g[a-1][b-1] = 1;
        g[b-1][a-1] = 1;
    }

    int ans = 0;
    vector<int> p(N);
    for (int i = 0; i < N; i++) p[i] = i;

    do {
        if (p[0] != 0) continue;

        for (int i = 0; i < N-1; i++) {
            if (g[p[i]][p[i+1]] == 0) break;
            if (i == N-2) ans++;
        }
    } while (next_permutation(p.begin(), p.end()));

    cout << ans << endl;
}