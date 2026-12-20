class Solution {
public:
    string minWindow(string s1, string s2) {
        int n = s1.size(), m = s2.size(), bestLen = INT_MAX, bestStart = -1;
        int i = 0;
        while (i < n) {
            int j = 0;
            while (i < n) {                                // forward: find where s2 ends
                if (s1[i] == s2[j] && ++j == m) break;
                i++;
            }
            if (i == n) break;                             // s2 not found any more
            int end = i;
            j = m - 1;
            while (j >= 0) {                               // backward: tightest start for this end
                if (s1[i] == s2[j]) j--;
                i--;
            }
            i++;                                           // i = start of the tight window
            if (end - i + 1 < bestLen) { bestLen = end - i + 1; bestStart = i; }
            i++;                                           // search again from start + 1
        }
        return bestStart == -1 ? "" : s1.substr(bestStart, bestLen);
    }
};
