#include <bits/stdc++.h>
using namespace std;

void pattern1(int n) {
    for (int i = 0; i < n; i++) {                   // har row (n rows)
        for (int j = 0; j < n; j++) cout << "* ";   // har row me n stars
        cout << "\n";                               // agli line
    }
}

int main() {
    pattern1(5);
    return 0;
}
