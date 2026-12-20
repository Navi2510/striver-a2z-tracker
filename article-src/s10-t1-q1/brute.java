import java.util.*;

class Solution {
    public int lengthOfLongestSubstring(String s) {
        int n = s.length(), best = 0;
        for (int i = 0; i < n; i++) {
            boolean[] seen = new boolean[256];             // chars inside s[i..j]
            for (int j = i; j < n; j++) {
                if (seen[s.charAt(j)]) break;              // repeat -> no longer substring from i works
                seen[s.charAt(j)] = true;
                best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }
}
