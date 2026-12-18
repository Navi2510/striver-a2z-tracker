#include <bits/stdc++.h>
using namespace std;

int main() {
    string s = "abcdabefc";
    int hash[26] = {0};
    for (char c : s) hash[c - 'a']++;
    string queries = "acz";
    for (size_t i = 0; i < queries.size(); i++) {
        cout << hash[queries[i] - 'a'] << (i + 1 < queries.size() ? " " : "\n");
    }
    return 0;
}
