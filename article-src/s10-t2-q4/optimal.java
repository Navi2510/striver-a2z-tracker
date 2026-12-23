import java.util.*;

class Solution {
    public String minWindow(String s1, String s2) {
        int n = s1.length(), m = s2.length(), bestLen = Integer.MAX_VALUE, bestStart = -1;
        int i = 0;

        // Step 1: har round
        while (i < n) {
            int j = 0;
            while (i < n) {
                if (s1.charAt(i) == s2.charAt(j) && ++j == m) break;   // forward: s2 kahan khatam hota
                i++;
            }

            if (i == n) break;   // ab s2 nahi milta
            int end = i;         // window ka end
            j = m - 1;

            while (j >= 0) {   // Step 2: backward: is end ke liye sabse tight start
                if (s1.charAt(i) == s2.charAt(j)) j--;
                i--;
            }

            i++;   // i = tight window ka start

            if (end - i + 1 < bestLen) {   // Step 3: chhoti → best (tie pe pehli rehti)
                bestLen = end - i + 1;
                bestStart = i;
            }

            i++;   // start + 1 se dobara dhoondo
        }

        return bestStart == -1 ? "" : s1.substring(bestStart, bestStart + bestLen);
    }
}
