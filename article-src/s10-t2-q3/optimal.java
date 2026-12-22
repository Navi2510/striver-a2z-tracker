import java.util.*;

class Solution {
    public String minWindow(String s, String t) {
        int[] need = new int[128];
        for (char c : t.toCharArray()) need[c]++;   // Step 1: t ke chars ki zaroorat
        int missing = t.length(), l = 0, bestLen = Integer.MAX_VALUE, bestStart = -1;   // cover nahi hue chars
        for (int r = 0; r < s.length(); r++) {
            if (need[s.charAt(r)]-- > 0) missing--;   // Step 2: expand: ek aur zaroori char cover
            while (missing == 0) {   // Step 3: valid → shrink try
                if (r - l + 1 < bestLen) { bestLen = r - l + 1; bestStart = l; }   // chhoti window → best
                if (++need[s.charAt(l)] > 0) missing++;   // zaroori char hata → invalid
                l++;
            }
        }
        return bestStart == -1 ? "" : s.substring(bestStart, bestStart + bestLen);   // Step 4: kuch nahi mila → ""
    }
}
