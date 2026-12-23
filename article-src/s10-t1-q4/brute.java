import java.util.*;

class Solution {
    public int characterReplacement(String s, int k) {
        int n = s.length(), best = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            int[] cnt = new int[26];
            int maxf = 0;   // sabse zyada aane wale letter ka count
            for (int j = i; j < n; j++) {
                maxf = Math.max(maxf, ++cnt[s.charAt(j) - 'A']);

                if ((j - i + 1) - maxf > k) break;   // Step 2: badalne wale k se zyada → stop
                best = Math.max(best, j - i + 1);    // length update
            }
        }

        return best;
    }
}
