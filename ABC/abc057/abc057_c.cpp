#include <bits/stdc++.h>
using namespace std;

int calc_digit(long long n) {
    int count = 0;
    while (n) {
        n /= 10;
        count++;
    }
    return count;
}

int F(long long A, long long B) {
    return max(calc_digit(A), calc_digit(B));
}

int main() {
    long long N;
    cin >> N;

    int ans = 11;
    for (long long i = 1; i * i <= N; i++) {
        if (N % i == 0) ans = min(ans, F(i, N/i));
    }

    cout << ans << endl;
}