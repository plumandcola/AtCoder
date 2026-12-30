#include <bits/stdc++.h>
using namespace std;

int main() {
    string A, B;
    cin >> A >> B;
    int n = A.size(), m = B.size();

    if (n > m) { // Aの桁数の方が多い場合
        cout << "GREATER" << endl;
        return 0;
    } else if (n < m) { // Bの桁数の方が多い場合
        cout << "LESS" << endl;
        return 0;
    }

    // 桁数が同じ場合
    for (int i = 0; i < n; i++) {
        if (A[i] - '0' > B[i] - '0') { // 上からi桁目でAの数字の方が大きい場合
            cout << "GREATER" << endl;
            return 0;
        } else if (A[i] - '0' < B[i] - '0') { // 上からi桁目でBの数字の方が大きい場合
            cout << "LESS" << endl;
            return 0;
        }
    }
    // 桁数も同じで全ての数字が同じだった場合
    cout << "EQUAL" << endl;
}