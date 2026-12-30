#include <bits/stdc++.h>
using namespace std;

int main() {
    long long n, ans1 = 0, ans2 = 0, s = 0;
    // ans1 := 第1項を正にして条件を満たすために必要な操作回数の最小値
    // ans2 := 第1項を負にして条件を満たすために必要な操作回数の最小値
    // s := 第i項までの和
    cin >> n;
    vector<long long> a(n);
    for (long long i = 0; i < n; i++) cin >> a[i];

    for (long long i = 0; i < n; i++) {
        if (i % 2 == 0) {
            ans1 += (s + a[i] > 0 ? 0 : 1 - (s + a[i]));
            s = (s + a[i] > 0 ? s + a[i] : 1);
        } else if (i % 2 == 1) {
            ans1 += (s + a[i] < 0 ? 0 : (s + a[i]) + 1);
            s = (s + a[i] < 0 ? s + a[i] : -1);
        }
    }

    s = 0;
    for (long long i = 0; i < n; i++) {
        if (i % 2 == 0) {
            ans2 += (s + a[i] < 0 ? 0 : (s + a[i]) + 1);
            s = (s + a[i] < 0 ? s + a[i] : -1);
        } else if (i % 2 == 1) {
            ans2 += (s + a[i] > 0 ? 0 : 1 - (s + a[i]));
            s = (s + a[i] > 0 ? s + a[i] : 1);
        }
    }

    cout << min(ans1, ans2) << endl;
}