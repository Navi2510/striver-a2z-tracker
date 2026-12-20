#include <bits/stdc++.h>
using namespace std;

// decimal -> binary string (repeated division by 2)
string toBinary(int n) {
    if (n == 0) return "0";
    string s;
    while (n > 0) {
        s += char('0' + n % 2);        // remainder = next bit from the right
        n /= 2;
    }
    reverse(s.begin(), s.end());
    return s;
}
// binary string -> decimal (each bit times its power of 2)
int toDecimal(const string& s) {
    int num = 0, p2 = 1;
    for (int i = (int)s.size() - 1; i >= 0; i--) {
        if (s[i] == '1') num += p2;
        p2 *= 2;
    }
    return num;
}
int main() {
    cout << "13 -> " << toBinary(13) << "\n";
    cout << "1101 -> " << toDecimal("1101") << "\n";
    int a = 13, b = 7;                 // 1101, 0111
    cout << "a & b = " << (a & b) << "\n";
    cout << "a | b = " << (a | b) << "\n";
    cout << "a ^ b = " << (a ^ b) << "\n";
    cout << "a << 1 = " << (a << 1) << "\n";
    cout << "a >> 1 = " << (a >> 1) << "\n";
    cout << "~a = " << (~a) << "\n";
    cout << "-13 in 32 bits = " << bitset<32>(-13).to_string() << "\n";
}
