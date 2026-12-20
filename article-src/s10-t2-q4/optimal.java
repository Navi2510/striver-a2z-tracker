import java.util.*;

class Solution {
    public String minWindow(String s1, String s2) {
        int n = s1.length(), m = s2.length(), bestLen = Integer.MAX_VALUE, bestStart = -1;
        int i = 0;
        while (i < n) {
            int j = 0;
            while (i < n) {                                // forward: find where s2 ends
                if (s1.charAt(i) == s2.charAt(j) && ++j == m) break;
                i++;
            }
            if (i == n) break;                             // s2 not found any more
            int end = i;
            j = m - 1;
            while (j >= 0) {                               // backward: tightest start for this end
                if (s1.charAt(i) == s2.charAt(j)) j--;
                i--;
            }
            i++;                                           // i = start of the tight window
            if (end - i + 1 < bestLen) { bestLen = end - i + 1; bestStart = i; }
            i++;                                           // search again from start + 1
        }
        return bestStart == -1 ? "" : s1.substring(bestStart, bestStart + bestLen);
    }
}
