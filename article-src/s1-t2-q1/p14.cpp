#include <bits/stdc++.h>
using namespace std;

void pattern14(int n) {
    for (int i = 0; i < n; i++) {                                     // row i
        for (char ch = 'A'; ch <= 'A' + i; ch++) cout << ch << " ";   // A se A+i tak
        cout << "\n";
    }
}

int main() {
    pattern14(5);
    return 0;
}
