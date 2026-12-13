#include <bits/stdc++.h>
using namespace std;

int main() {
    long long N, mod = 1000000007;
    cin >> N;

    vector<long long> spf(N+1); // spf = smallest prime factor = 最小素因数
    for (long long i = 2; i <= N; i++) spf[i] = i;
    for (long long p = 2; p * p <= N; p++) {
        for (long long i = p * p; i <= N; i += p) {
            spf[i] = min(spf[i], p);
        }
    }

    unordered_map<long long, long long> prime_factors;
    for (long long n = 2; n <= N; n++) {
        long long m = n;
        while (m != 1) {
            prime_factors[spf[m]]++;
            m /= spf[m];
        }
    }

    long long ans = 1;
    for (auto [p, count] : prime_factors) {
        ans = ans * (prime_factors[p] + 1) % mod;
    }

    cout << ans << endl;
}