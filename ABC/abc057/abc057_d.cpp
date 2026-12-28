#include <bits/stdc++.h>
using namespace std;

int main() {
    long long N, A, B;
    cin >> N >> A >> B;
    vector<long long> v(N);
    for (long long i = 0; i < N; i++) cin >> v[i];

    sort(v.begin(), v.end(), greater<long long>{});

    long double s = 0;
    for (long long i = 0; i < A; i++) s += v[i];
    cout << fixed << setprecision(10) << s / A << endl;

    vector<vector<long long>> c(N+1, vector<long long>(0)); // パスカルの三角形を用いて二項係数を求める
    for (long long i = 0; i <= N; i++) {
        c[i].push_back(1);
        for (long long j = 1; j <= i-1; j++) c[i].push_back(c[i-1][j-1] + c[i-1][j]);
        c[i].push_back(1);
    }

    if (v[0] != v[A-1]) {
        long long n = count(v.begin(), v.end(), v[A-1]); // v[A-1]の個数
        long long k = 0; // 選ぶ必要のある、v[A-1]の個数
        for (long long i = 0; i < A; i++) {
            if (v[i] == v[A-1]) k++;
        }
        cout << c[n][k];
    } else {
        long long ans = 0;
        long long n = count(v.begin(), v.end(), v[A-1]); // v[A-1]の個数
        for (int k = A; k <= min(n, B); k++) ans += c[n][k];
        cout << ans << endl;
    }
}