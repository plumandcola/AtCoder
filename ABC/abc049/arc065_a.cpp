#include <bits/stdc++.h>
using namespace std;

int main() {
    string S;
    cin >> S;

    int i = S.size();
    while (true) {
        if (i >= 5 && S.substr(i-5, 5) == "dream") i -= 5;
        else if (i >= 7 && S.substr(i-7, 7) == "dreamer") i -= 7;
        else if (i >= 5 && S.substr(i-5, 5) == "erase") i -= 5;
        else if (i >= 6 && S.substr(i-6, 6) == "eraser") i -= 6;
        else break;
    }

    cout << (i == 0 ? "YES" : "NO") << endl;
}