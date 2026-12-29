#include <bits/stdc++.h>
using namespace std;

int main() {
    long long n, m, mod = 1000000007;
    cin >> n >> m;

    vector<long long> x(n);
    for (int i = 0; i < n; i++) cin >> x[i];

    vector<long long> y(m);
    for (int i = 0; i < m; i++) cin >> y[i];

    long long s_x = 0, s_y = 0;
    for (long long i = 0; i < n; i++) {
        s_x = (s_x + x[i] * (2*i - n + 1)) % mod;
    }
    for (long long i = 0; i < m; i++) {
        s_y = (s_y + y[i] * (2*i - m + 1)) % mod;
    }

    long long ans = (s_x * s_y % mod + mod) % mod;

    cout << ans << endl;
}