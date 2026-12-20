class Solution {
public:
    string minWindow(string s, string t) {
        vector<int> need(128, 0);
        for (char c : t) need[c]++;
        int missing = t.size(), l = 0, bestLen = INT_MAX, bestStart = -1;
        for (int r = 0; r < (int)s.size(); r++) {
            if (need[s[r]]-- > 0) missing--;               // expand: cover one more needed char
            while (missing == 0) {                         // valid -> try to shrink
                if (r - l + 1 < bestLen) { bestLen = r - l + 1; bestStart = l; }
                if (++need[s[l]] > 0) missing++;           // removing a needed char breaks it
                l++;
            }
        }
        return bestStart == -1 ? "" : s.substr(bestStart, bestLen);
    }
};
