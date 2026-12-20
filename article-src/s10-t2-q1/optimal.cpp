class Solution {
public:
    int lengthOfLongestSubstringKDistinct(string s, int k) {
        vector<int> cnt(256, 0);
        int l = 0, distinct = 0, best = 0;
        for (int r = 0; r < (int)s.size(); r++) {
            if (cnt[(unsigned char)s[r]]++ == 0) distinct++;
            if (distinct > k) {                            // slide by one; length never drops
                if (--cnt[(unsigned char)s[l]] == 0) distinct--;
                l++;
            }
            if (distinct <= k) best = max(best, r - l + 1);
        }
        return best;
    }
};
