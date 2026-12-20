class Solution {
public:
    string minWindow(string s1, string s2) {
        int n = s1.size(), m = s2.size(), bestLen = INT_MAX, bestStart = -1;
        for (int i = 0; i < n; i++) {
            if (s1[i] != s2[0]) continue;                  // window must start with s2[0]
            int j = 0, k = i;
            while (k < n && j < m) {                       // greedy match s2 from position i
                if (s1[k] == s2[j]) j++;
                k++;
            }
            if (j == m && k - i < bestLen) { bestLen = k - i; bestStart = i; }   // window s1[i..k-1]
        }
        return bestStart == -1 ? "" : s1.substr(bestStart, bestLen);
    }
};
