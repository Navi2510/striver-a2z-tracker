#include <bits/stdc++.h>
using namespace std;

void pattern16(int n) {
    for (int i = 0; i < n; i++) {
        char ch = (char)('A' + i);
        for (int j = 0; j <= i; j++) cout << ch << " ";
        cout << "\n";
    }
}

int main() {
    pattern16(5);
    return 0;
}
