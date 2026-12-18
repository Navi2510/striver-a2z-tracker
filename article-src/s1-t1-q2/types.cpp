#include <bits/stdc++.h>
using namespace std;

int main() {
    int a = 100000, b = 100000;
    // a * b in int overflows (undefined behaviour in C++); this shows the wrapped value
    long long wrong = (int)((unsigned)a * (unsigned)b);
    long long right = 1LL * a * b;                          // promote first, then multiply
    cout << "wrong = " << wrong << "\n";
    cout << "right = " << right << "\n";
    return 0;
}
