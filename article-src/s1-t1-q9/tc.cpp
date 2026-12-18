#include <bits/stdc++.h>
using namespace std;

int main() {
    int n = 10, nested = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < i; j++) {
            nested++;                      // runs n(n-1)/2 times -> O(n^2)
        }
    }
    cout << "nested = " << nested << "\n";

    int m = 16, halving = 0;
    while (m > 1) {
        m /= 2;                            // halves every step -> O(log n)
        halving++;
    }
    cout << "halving = " << halving << "\n";
    return 0;
}
