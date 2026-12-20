#include <bits/stdc++.h>
using namespace std;

int main() {
    int N, A;
    cin >> N;

    unordered_set<int> nums;
    for (int i = 0; i < N; i++) {
        cin >> A;
        nums.insert(A);
    }

    int k = nums.size();
    if (k % 2 == 0) k--;
    
    cout << k << endl;
}