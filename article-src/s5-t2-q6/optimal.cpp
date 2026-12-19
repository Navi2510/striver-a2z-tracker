class Solution {
    int bestL = 0, bestLen = 0;
    // grow outward while both ends match
    void expand(const string& s, int l, int r) {
        while (l >= 0 && r < (int) s.size() && s[l] == s[r]) { l--; r++; }
        int len = r - l - 1;                          // palindrome is s[l+1..r-1]
        if (len > bestLen) { bestLen = len; bestL = l + 1; }
    }
public:
    string longestPalindrome(string s) {
        for (int c = 0; c < (int) s.size(); c++) {
            expand(s, c, c);                          // odd length, centre at c
            expand(s, c, c + 1);                      // even length, centre between c and c+1
        }
        return s.substr(bestL, bestLen);
    }
};
