#include <bits/stdc++.h>
using namespace std;

void pattern13(int n) {
    int num = 1;
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= i; j++) {
            cout << num << " ";
            num++;
        }
        cout << "\n";
    }
}

int main() {
    pattern13(5);
    return 0;
}
