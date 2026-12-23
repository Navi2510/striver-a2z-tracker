class Solution {
public:
    int characterReplacement(string s, int k) {
        vector<int> cnt(26, 0);

        int l = 0, maxf = 0, best = 0;   // Step 1: char add; maxf kabhi kam nahi karte
        for (int r = 0; r < (int)s.size(); r++) {
            maxf = max(maxf, ++cnt[s[r] - 'A']);

            if ((r - l + 1) - maxf > k) {   // Step 2: invalid → l ek step
                cnt[s[l] - 'A']--;
                l++;
            }

            best = max(best, r - l + 1);   // Step 3: best update
        }

        return best;
    }
};
