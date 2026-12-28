#include <bits/stdc++.h>
using namespace std;

int main() {
    int N, M;
    cin >> N >> M;

    vector<int> a(N), b(N), c(M), d(M);
    for (int i = 0; i < N; i++) cin >> a[i] >> b[i];
    for (int j = 0; j < M; j++) cin >> c[j] >> d[j];

    for (int i = 0; i < N; i++) {
        int ans, min_dist = 1 << 30;
        for (int j = 0; j < M; j++) {
            int dist = abs(a[i] - c[j]) + abs(b[i] - d[j]);
            if (dist < min_dist) {
                ans = j;
                min_dist = dist;
            }
        }
        cout << ans + 1 << endl;
    }
}