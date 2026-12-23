class Solution {
public:
    string minWindow(string s1, string s2) {
        int n = s1.size(), m = s2.size(), bestLen = INT_MAX, bestStart = -1;
        int i = 0;

        // Step 1: har round
        while (i < n) {
            int j = 0;
            while (i < n) {
                if (s1[i] == s2[j] && ++j == m) break;   // forward: s2 kahan khatam hota
                i++;
            }

            if (i == n) break;   // ab s2 nahi milta
            int end = i;         // window ka end
            j = m - 1;

            while (j >= 0) {   // Step 2: backward: is end ke liye sabse tight start
                if (s1[i] == s2[j]) j--;
                i--;
            }

            i++;   // i = tight window ka start

            if (end - i + 1 < bestLen) {   // Step 3: chhoti → best (tie pe pehli rehti)
                bestLen = end - i + 1;
                bestStart = i;
            }

            i++;   // start + 1 se dobara dhoondo
        }

        return bestStart == -1 ? "" : s1.substr(bestStart, bestLen);
    }
};
