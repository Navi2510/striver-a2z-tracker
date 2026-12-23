#include <bits/stdc++.h>
using namespace std;

void pattern17(int n) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n - i - 1; j++) cout << " ";   // left spaces
        char ch = 'A';                                     // har row A se
        int breakpoint = (2 * i + 1) / 2;                  // beech tak letter badhao, phir ghatao
        for (int j = 1; j <= 2 * i + 1; j++) {
            cout << ch;
            if (j <= breakpoint)
                ch++;   // A B C ...
            else
                ch--;   // ... C B A
        }

        for (int j = 0; j < n - i - 1; j++) cout << " ";
        cout << "\n";
    }
}

int main() {
    pattern17(5);
    return 0;
}
