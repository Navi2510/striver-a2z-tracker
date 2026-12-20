class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        vector<int> cnt(256, 0);                           // counts inside the window [l..r]
        int l = 0, best = 0;
        for (int r = 0; r < (int)s.size(); r++) {
            unsigned char c = s[r];
            cnt[c]++;
            while (cnt[c] > 1) cnt[(unsigned char)s[l++]]--;   // shrink until c is unique again
            best = max(best, r - l + 1);
        }
        return best;
    }
};
