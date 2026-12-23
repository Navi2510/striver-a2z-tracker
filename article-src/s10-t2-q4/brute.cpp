class Solution {
public:
    string minWindow(string s1, string s2) {
        int n = s1.size(), m = s2.size(), bestLen = INT_MAX, bestStart = -1;
        for (int i = 0; i < n; i++) {
            if (s1[i] != s2[0]) continue;   // window s2[0] se hi shuru hogi
            int j = 0, k = i;

            while (k < n && j < m) {   // Step 1: i se greedy match
                if (s1[k] == s2[j]) j++;
                k++;
            }

            if (j == m && k - i < bestLen) {   // Step 2: poora match → chhoti window ho to best
                bestLen = k - i;
                bestStart = i;
            }
        }

        return bestStart == -1 ? "" : s1.substr(bestStart, bestLen);   // kuch nahi → ""
    }
};
