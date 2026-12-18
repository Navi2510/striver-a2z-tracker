#include <bits/stdc++.h>
using namespace std;

int main() {
    int arr[] = {10, 20, 30, 40};
    int n = 4;
    for (int i = 0; i < n; i++) {
        cout << arr[i] << " ";
    }
    cout << "\n";
    cout << "length = " << n << "\n";

    string s = "hello";
    cout << s[1] << " " << s.size() << "\n";
    s[0] = 'H';                  // C++ strings are mutable
    cout << s << "\n";
    return 0;
}
