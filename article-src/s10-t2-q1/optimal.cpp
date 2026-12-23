class Solution {
public:
    int lengthOfLongestSubstringKDistinct(string s, int k) {
        vector<int> cnt(256, 0);
        int l = 0, distinct = 0, best = 0;

        for (int r = 0; r < (int)s.size(); r++) {   // Step 1: r ka char add
            if (cnt[(unsigned char)s[r]]++ == 0) distinct++;

            if (distinct > k) {                                    // Step 2: invalid → l ek step (length kabhi nahi ghatti)
                if (--cnt[(unsigned char)s[l]] == 0) distinct--;   // count 0 → distinct kam
                l++;
            }

            if (distinct <= k) best = max(best, r - l + 1);   // Step 3: valid ho tabhi best
        }

        return best;
    }
};
