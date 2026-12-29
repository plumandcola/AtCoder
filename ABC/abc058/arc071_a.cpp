#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;

    vector<map<char, int>> count(n);
    for (int i = 0; i < n; i++) {
        string S;
        cin >> S;
        for (char c : S) {
            count[i][c]++;
        }
    }

    for (char c = 'a'; c <= 'z'; c++) {
        int m = 1 << 30; // cの出現回数の最小値
        for (int i = 0; i < n; i++) {
            m = min(m, count[i][c]);
        }
        cout << string(m, c);
    }
    cout << endl; // 改行
}