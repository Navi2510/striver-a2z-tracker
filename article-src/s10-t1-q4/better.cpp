class Solution {
public:
    int characterReplacement(string s, int k) {
        vector<int> cnt(26, 0);
        int l = 0, best = 0;
        for (int r = 0; r < (int)s.size(); r++) {
            cnt[s[r] - 'A']++;   // Step 1: char add
            while (true) {
                int maxf = *max_element(cnt.begin(), cnt.end());   // window ka asli max frequency
                if ((r - l + 1) - maxf <= k) break;                // valid → shrink band

                cnt[s[l++] - 'A']--;   // Step 2: invalid → left se hatao
            }

            best = max(best, r - l + 1);   // Step 3: best update
        }

        return best;
    }
};
