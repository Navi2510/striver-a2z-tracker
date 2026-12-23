#include <bits/stdc++.h>
using namespace std;

void pattern8(int n) {
    for (int i = 0; i < n; i++) {                                    // row i (ulta pyramid)
        for (int j = 0; j < i; j++) cout << " ";                     // left spaces: i
        for (int j = 0; j < 2 * n - (2 * i + 1); j++) cout << "*";   // stars: 2n-(2i+1), har row 2 kam
        for (int j = 0; j < i; j++) cout << " ";
        cout << "\n";
    }
}

int main() {
    pattern8(5);
    return 0;
}
