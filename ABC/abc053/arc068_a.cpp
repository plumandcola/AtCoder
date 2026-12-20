#include <bits/stdc++.h>
using namespace std;

int main() {
    long long x;
    cin >> x;

    long long ans = x / 11 * 2, r = x % 11;
    if (1 <= r && r <= 6) ans += 1;
    else if (7 <= r) ans += 2;

    cout << ans << endl;
}