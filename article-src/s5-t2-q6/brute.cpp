class Solution {
    bool isPal(const string& s, int l, int r) {
        while (l < r) if (s[l++] != s[r--]) return false;
        return true;
    }
public:
    string longestPalindrome(string s) {
        int n = s.size(), bestL = 0, bestLen = 1;
        for (int i = 0; i < n; i++) {
            for (int j = i + bestLen; j < n; j++) {   // only longer than the best so far
                if (isPal(s, i, j)) { bestL = i; bestLen = j - i + 1; }
            }
        }
        return s.substr(bestL, bestLen);
    }
};
