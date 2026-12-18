#include <bits/stdc++.h>
using namespace std;

int main() {
    string s = "banana";
    map<char, int> freq;                       // sorted by key
    for (char c : s) freq[c]++;
    cout << "{";
    bool first = true;
    for (auto& [k, v] : freq) { cout << (first ? "" : ", ") << k << "=" << v; first = false; }
    cout << "}\n";
    unordered_map<string, int> age;            // O(1) average
    age["ram"] = 20;
    cout << age["ram"] << " " << (age.count("shyam") ? "true" : "false") << "\n";
    return 0;
}
