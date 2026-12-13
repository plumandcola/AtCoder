#include <bits/stdc++.h>
using namespace std;

int main() {
    int N, x = 0, ans = 0;
    string S;
    cin >> N >> S;
    for (char c : S) {
        if (c == 'I') {
            x++;
            ans = max(ans, x);
        } else if (c == 'D') {
            x--;
        }
    }

    cout << ans << endl;
}