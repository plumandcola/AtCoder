#include <bits/stdc++.h>
using namespace std;

long long pow(long long a, long long b, long long m) {
    // 繰り返し二乗法を用いて、aのb乗をmで割った余りを求める
    long long result = 1;
    while (b) {
        if (b & 1) result = result * a % m;
        a = a * a % m;
        b >>= 1;
    }
    return result;
}

int main() {
    int N, A;
    cin >> N;
    map<int, int> count;
    for (int i = 0; i < N; i++) {
        cin >> A;
        count[A]++;
    }

    bool ans = true;
    if (N % 2 == 1) {
        if (count[0] != 1) ans = false;
        for (int i = 2; i < N; i += 2) {
            if (count[i] != 2) ans = false;
        }
    } else if (N % 2 == 0) {
        for (int i = 1; i < N; i += 2) {
            if (count[i] != 2) ans = false;
        }
    }

    if (ans == false) cout << 0 << endl;
    else {
        long long mod = 1000000007;
        cout << pow(2, N / 2, mod) << endl;
    }
}