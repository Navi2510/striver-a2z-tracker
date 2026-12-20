class Solution {
public:
    int lengthOfLongestSubstringKDistinct(string s, int k) {
        vector<int> cnt(256, 0);
        int l = 0, distinct = 0, best = 0;
        for (int r = 0; r < (int)s.size(); r++) {
            if (cnt[(unsigned char)s[r]]++ == 0) distinct++;
            while (distinct > k) {                         // shrink until at most k distinct
                if (--cnt[(unsigned char)s[l]] == 0) distinct--;
                l++;
            }
            best = max(best, r - l + 1);
        }
        return best;
    }
};
