#include <bits/stdc++.h>
using namespace std;

int main() {
    long long N, mod = 1000000007;
    cin >> N;

    long long ans = 1;
    vector<bool> is_prime(N+1, true);
    is_prime[0] = false;
    is_prime[1] = false;
    for (long long p = 2; p <= N; p++) {
        if (is_prime[p]) {
            for (long long n = p*p; n <= N; n += p) {
                is_prime[n] = false;
            }

            long long count = 0;
            long long n = N;
            while (n) { // p, p^2, p^3, ...の倍数の個数を足していく
                count += n / p;
                n /= p;
            }
            ans = ans * (count + 1) % mod;
        }
    }

    cout << ans << endl;
}