class Solution {
public:
    string minWindow(string s, string t) {
        vector<int> need(128, 0);

        for (char c : t) need[c]++;   // Step 1: t ke chars ki zaroorat
        // cover nahi hue chars
        int missing = t.size(), l = 0, bestLen = INT_MAX, bestStart = -1;
        for (int r = 0; r < (int)s.size(); r++) {
            if (need[s[r]]-- > 0) missing--;   // Step 2: expand: ek aur zaroori char cover

            while (missing == 0) {           // Step 3: valid → shrink try
                if (r - l + 1 < bestLen) {   // chhoti window → best
                    bestLen = r - l + 1;
                    bestStart = l;
                }

                if (++need[s[l]] > 0) missing++;   // zaroori char hata → invalid
                l++;
            }
        }

        return bestStart == -1 ? "" : s.substr(bestStart, bestLen);   // Step 4: kuch nahi mila → ""
    }
};
