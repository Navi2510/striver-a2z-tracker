class Solution {
public:
    string minWindow(string s, string t) {
        int n = s.size(), bestLen = INT_MAX, bestStart = -1;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            vector<int> need(128, 0);
            for (char c : t) need[c]++;   // t ke chars ki zaroorat
            int missing = t.size();       // kitne chars abhi cover nahi
            for (int j = i; j < n; j++) {
                if (need[s[j]]-- > 0) missing--;   // Step 2: zaroori char cover hua
                if (missing == 0) {                // s[i..j] t cover karta → best check, stop
                    if (j - i + 1 < bestLen) {
                        bestLen = j - i + 1;
                        bestStart = i;
                    }

                    break;
                }
            }
        }

        return bestStart == -1 ? "" : s.substr(bestStart, bestLen);
    }
};
