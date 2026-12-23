#include <bits/stdc++.h>
using namespace std;

void pattern9(int n) {
    // upper half: pyramid (pattern 7)
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n - i - 1; j++) cout << " ";   // spaces n-i-1
        for (int j = 0; j < 2 * i + 1; j++) cout << "*";   // stars 2i+1
        cout << "\n";
    }

    // lower half: ulta pyramid (pattern 8)
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < i; j++) cout << " ";                     // spaces i
        for (int j = 0; j < 2 * n - (2 * i + 1); j++) cout << "*";   // stars 2n-(2i+1)
        cout << "\n";
    }
}

int main() {
    pattern9(5);
    return 0;
}
