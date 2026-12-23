class Solution {
public:
    int characterReplacement(string s, int k) {
        int n = s.size(), best = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            vector<int> cnt(26, 0);
            int maxf = 0;   // sabse zyada aane wale letter ka count
            for (int j = i; j < n; j++) {
                maxf = max(maxf, ++cnt[s[j] - 'A']);

                if ((j - i + 1) - maxf > k) break;   // Step 2: badalne wale k se zyada → stop
                best = max(best, j - i + 1);         // length update
            }
        }

        return best;
    }
};
