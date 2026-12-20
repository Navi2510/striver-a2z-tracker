class Solution {
public:
    int characterReplacement(string s, int k) {
        vector<int> cnt(26, 0);
        int l = 0, best = 0;
        for (int r = 0; r < (int)s.size(); r++) {
            cnt[s[r] - 'A']++;
            while (true) {
                int maxf = *max_element(cnt.begin(), cnt.end());   // true max frequency
                if ((r - l + 1) - maxf <= k) break;
                cnt[s[l++] - 'A']--;                       // shrink
            }
            best = max(best, r - l + 1);
        }
        return best;
    }
};
