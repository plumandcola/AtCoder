#include <bits/stdc++.h>
using namespace std;

int main() {
    int N, M;
    cin >> N >> M;

    vector<vector<int>> d(N, vector<int>(N, 1 << 29));
    for (int i = 0; i < N; i++) d[i][i] = 0;

    vector<int> a(M), b(M), c(M);
    for (int i = 0; i < M; i++) {
        cin >> a[i] >> b[i] >> c[i];
        a[i]--;
        b[i]--;
        d[a[i]][b[i]] = c[i];
        d[b[i]][a[i]] = c[i];
    }

    // ワーシャルフロイド法
    for (int k = 0; k < N; k++) {
        for (int s = 0; s < N; s++) {
            for (int t = 0; t < N; t++) {
                d[s][t] = min(d[s][t], d[s][k] + d[k][t]);
            }
        }
    }

    vector<bool> ans(M, false);
    for (int i = 0; i < M; i++) {
        for (int s = 0; s < N; s++) {
            for (int t = 0; t < N; t++) {
                if (d[s][a[i]] + c[i] + d[b[i]][t] == d[s][t]) {
                    ans[i] = true;
                }
            }
        }
    }

    int s = 0;
    for (int i = 0; i < M; i++) {
        if (ans[i] == false) {
            s++;
        }
    }
    cout << s << endl;
}