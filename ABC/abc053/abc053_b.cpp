#include <bits/stdc++.h>
using namespace std;

int main() {
    string s;
    cin >> s;

    int n = s.size(), a, z;

    for (int i = 0; i < n; i++) {
        if (s[i] == 'A') {
            a = i;
            break;
        }
    }

    for (int i = n-1; i >= 0; i--) {
        if (s[i] == 'Z') {
            z = i;
            break;
        }
    }

    cout << z - a + 1 << endl;
}