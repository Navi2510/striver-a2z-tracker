class Solution {
public:
    int lengthOfLongestSubstringKDistinct(string s, int k) {
        int n = s.size(), best = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            vector<int> cnt(256, 0);
            int distinct = 0;
            for (int j = i; j < n; j++) {
                if (cnt[(unsigned char)s[j]]++ == 0) distinct++;   // naya char → distinct+1

                if (distinct > k) break;       // Step 2: k se zyada → stop
                best = max(best, j - i + 1);   // length update
            }
        }

        return best;
    }
};
