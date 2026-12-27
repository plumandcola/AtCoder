#include <bits/stdc++.h>
using namespace std;

int main() {
    int N;
    string s;
    cin >> N >> s;

    for (int b = 0; b < 4; b++) { // 1番とN番の動物を決める
        vector<bool> honest(N, false);
        honest[0] = b & 1;
        honest[N-1] = (b >> 1) & 1;

        honest[1] = honest[0] ^ (s[0] == 'o') ^ honest[N-1];

        for (int i = 1; i < N-2; i++) {
            honest[i+1] = honest[i] ^ (s[i] == 'o') ^ honest[i-1];
        }

        if (honest[N-2] ^ (s[N-2] == 'o') ^ (honest[N-3] != honest[N-1])) continue;
        if (honest[N-1] ^ (s[N-1] == 'o') ^ (honest[N-2] != honest[0])) continue;

        for (int i = 0; i < N; i++) {
            cout << (honest[i] == true ? "S" : "W");
        }
        cout << endl; // 改行
        return 0;
    }

    cout << -1 << endl;
}