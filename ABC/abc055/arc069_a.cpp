#include <bits/stdc++.h>
using namespace std;

int main() {
    long long N, M;
    cin >> N >> M;

    cout << min(M / 2, (2*N + M) / 4) << endl;
}