#include <bits/stdc++.h>
using namespace std;

void pattern16(int n) {
    for (int i = 0; i < n; i++) {                         // row i
        char ch = (char)('A' + i);                        // row ka letter: A+i
        for (int j = 0; j <= i; j++) cout << ch << " ";   // i+1 baar
        cout << "\n";
    }
}

int main() {
    pattern16(5);
    return 0;
}
