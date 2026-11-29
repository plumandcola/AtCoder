#include <bits/stdc++.h>
using namespace std;

int main() {
    long long N, x;
    cin >> N >> x;
    vector<long long> a(N);
    for (long long i = 0; i < N; i++) cin >> a[i];

    long long ans = max(0LL, a[0] - x);
    a[0] = min(a[0], x);
    for (long long i = 0; i < N-1; i++) {
        if (a[i] + a[i+1] > x) {
            ans += a[i+1] - (x - a[i]);
            a[i+1] = x - a[i];
        }
    }

    cout << ans << endl;
}