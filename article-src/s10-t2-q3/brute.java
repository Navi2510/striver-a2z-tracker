import java.util.*;

class Solution {
    public String minWindow(String s, String t) {
        int n = s.length(), bestLen = Integer.MAX_VALUE, bestStart = -1;
        for (int i = 0; i < n; i++) {
            int[] need = new int[128];
            for (char c : t.toCharArray()) need[c]++;
            int missing = t.length();
            for (int j = i; j < n; j++) {
                if (need[s.charAt(j)]-- > 0) missing--;    // a needed char got covered
                if (missing == 0) {                        // s[i..j] covers t
                    if (j - i + 1 < bestLen) { bestLen = j - i + 1; bestStart = i; }
                    break;
                }
            }
        }
        return bestStart == -1 ? "" : s.substring(bestStart, bestStart + bestLen);
    }
}
