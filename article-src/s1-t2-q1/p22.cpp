#include <bits/stdc++.h>
using namespace std;

void pattern22(int n) {
    for (int i = 0; i < 2 * n - 1; i++) {   // (2n-1) x (2n-1) grid
        for (int j = 0; j < 2 * n - 1; j++) {
            // char diwaaron se doori
            int top = i, left = j, right = (2 * n - 2) - j, down = (2 * n - 2) - i;
            cout << n - min(min(top, down), min(left, right)) << " ";   // value = n - (sabse paas wali diwaar ki doori)
        }

        cout << "\n";
    }
}

int main() {
    pattern22(5);
    return 0;
}
