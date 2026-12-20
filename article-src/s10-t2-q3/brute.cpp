class Solution {
public:
    string minWindow(string s, string t) {
        int n = s.size(), bestLen = INT_MAX, bestStart = -1;
        for (int i = 0; i < n; i++) {
            vector<int> need(128, 0);
            for (char c : t) need[c]++;
            int missing = t.size();
            for (int j = i; j < n; j++) {
                if (need[s[j]]-- > 0) missing--;           // a needed char got covered
                if (missing == 0) {                        // s[i..j] covers t
                    if (j - i + 1 < bestLen) { bestLen = j - i + 1; bestStart = i; }
                    break;
                }
            }
        }
        return bestStart == -1 ? "" : s.substr(bestStart, bestLen);
    }
};
