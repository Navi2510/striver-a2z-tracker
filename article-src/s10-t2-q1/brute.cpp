class Solution {
public:
    int lengthOfLongestSubstringKDistinct(string s, int k) {
        int n = s.size(), best = 0;
        for (int i = 0; i < n; i++) {
            vector<int> cnt(256, 0);
            int distinct = 0;
            for (int j = i; j < n; j++) {
                if (cnt[(unsigned char)s[j]]++ == 0) distinct++;
                if (distinct > k) break;
                best = max(best, j - i + 1);
            }
        }
        return best;
    }
};
