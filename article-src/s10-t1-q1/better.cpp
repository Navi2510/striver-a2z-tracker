class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        vector<int> cnt(256, 0);   // window [l..r] me counts
        int l = 0, best = 0;

        for (int r = 0; r < (int)s.size(); r++) {   // Step 1: r se window badhao
            unsigned char c = s[r];
            cnt[c]++;   // naya char add

            while (cnt[c] > 1) cnt[(unsigned char)s[l++]]--;   // Step 2: repeat → left se hatao jab tak c unique na ho

            best = max(best, r - l + 1);   // Step 3: best update
        }

        return best;
    }
};
