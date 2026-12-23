import java.util.*;

class Solution {
    public String minWindow(String s, String t) {
        int n = s.length(), bestLen = Integer.MAX_VALUE, bestStart = -1;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            int[] need = new int[128];
            for (char c : t.toCharArray()) need[c]++;   // t ke chars ki zaroorat
            int missing = t.length();                   // kitne chars abhi cover nahi
            for (int j = i; j < n; j++) {
                if (need[s.charAt(j)]-- > 0) missing--;   // Step 2: zaroori char cover hua
                if (missing == 0) {                       // s[i..j] t cover karta → best check, stop
                    if (j - i + 1 < bestLen) {
                        bestLen = j - i + 1;
                        bestStart = i;
                    }

                    break;
                }
            }
        }

        return bestStart == -1 ? "" : s.substring(bestStart, bestStart + bestLen);
    }
}
