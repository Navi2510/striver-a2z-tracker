class Solution {
public:
    int lengthOfLongestSubstringKDistinct(string s, int k) {
        vector<int> cnt(256, 0);
        int l = 0, distinct = 0, best = 0;

        for (int r = 0; r < (int)s.size(); r++) {   // Step 1: r ka char add
            if (cnt[(unsigned char)s[r]]++ == 0) distinct++;

            while (distinct > k) {                                 // Step 2: zyada distinct → left se hatao
                if (--cnt[(unsigned char)s[l]] == 0) distinct--;   // count 0 → ek distinct kam
                l++;
            }

            best = max(best, r - l + 1);   // Step 3: best
        }

        return best;
    }
};
