#include <bits/stdc++.h>
using namespace std;

int main() {
    long long N, mod = 1000000007;
    cin >> N;

    unordered_map<long long, long long> prime_factors;
    for (long long n = 2; n <= N; n++) {
        long long m = n;
        for (long long i = 2; i * i <= n; i++) {
            while (m % i == 0) {
                prime_factors[i]++;
                m /= i;
            }
        }
        if (m != 1) prime_factors[m]++;
    }

    long long ans = 1;
    for (auto [p, count] : prime_factors) {
        ans = ans * (prime_factors[p] + 1) % mod;
    }

    cout << ans << endl;
}