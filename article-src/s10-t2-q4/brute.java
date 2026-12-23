import java.util.*;

class Solution {
    public String minWindow(String s1, String s2) {
        int n = s1.length(), m = s2.length(), bestLen = Integer.MAX_VALUE, bestStart = -1;
        for (int i = 0; i < n; i++) {
            if (s1.charAt(i) != s2.charAt(0)) continue;   // window s2[0] se hi shuru hogi
            int j = 0, k = i;

            while (k < n && j < m) {   // Step 1: i se greedy match
                if (s1.charAt(k) == s2.charAt(j)) j++;
                k++;
            }

            if (j == m && k - i < bestLen) {   // Step 2: poora match → chhoti window ho to best
                bestLen = k - i;
                bestStart = i;
            }
        }

        // kuch nahi → ""
        return bestStart == -1 ? "" : s1.substring(bestStart, bestStart + bestLen);
    }
}
