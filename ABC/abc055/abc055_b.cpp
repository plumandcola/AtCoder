#include <bits/stdc++.h>
using namespace std;

int main() {
    long long N, mod = 1000000007;
    cin >> N;

    long long ans = 1;
    for (long long i = 2; i <= N; i++) {
        ans = ans * i % mod;
    }

    cout << ans << endl;
}