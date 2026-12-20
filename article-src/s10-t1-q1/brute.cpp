class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        int n = s.size(), best = 0;
        for (int i = 0; i < n; i++) {
            vector<bool> seen(256, false);                 // chars inside s[i..j]
            for (int j = i; j < n; j++) {
                if (seen[(unsigned char)s[j]]) break;      // repeat -> no longer substring from i works
                seen[(unsigned char)s[j]] = true;
                best = max(best, j - i + 1);
            }
        }
        return best;
    }
};
