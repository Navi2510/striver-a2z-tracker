#include <bits/stdc++.h>
using namespace std;

int main() {
    string s = "abcdabefc";

    int hash[26] = {0};                 // Step 1: 26 letters ka count array
    for (char c : s) hash[c - 'a']++;   // precompute: har char ka count (a → 0)
    string queries = "acz";
    for (size_t i = 0; i < queries.size(); i++) {
        // Step 2: har query O(1) me
        cout << hash[queries[i] - 'a'] << (i + 1 < queries.size() ? " " : "\n");
    }

    return 0;
}
