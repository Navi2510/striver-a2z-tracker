#include <bits/stdc++.h>
using namespace std;

void pattern18(int n) {
    for (int i = 0; i < n; i++) {   // row i
        for (char ch = (char)('A' + n - 1 - i); ch <= 'A' + n - 1; ch++) cout << ch << " ";   // last letter se i peeche se shuru, last tak
        cout << "\n";
    }
}

int main() {
    pattern18(5);
    return 0;
}
