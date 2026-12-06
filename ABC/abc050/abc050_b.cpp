#include <bits/stdc++.h>
using namespace std;

int main() {
    int N, M, P, X, s = 0;
    cin >> N;
    vector<int> T(N);
    for (int i = 0; i < N; i++) {
        cin >> T[i];
        s += T[i];
    }

    cin >> M;
    for (int i = 0; i < M; i++) {
        cin >> P >> X;
        
        cout << s - T[P-1] + X << endl;
    }
}