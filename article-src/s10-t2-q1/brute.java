import java.util.*;

class Solution {
    public int lengthOfLongestSubstringKDistinct(String s, int k) {
        int n = s.length(), best = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            int[] cnt = new int[256];
            int distinct = 0;
            for (int j = i; j < n; j++) {
                if (cnt[s.charAt(j)]++ == 0) distinct++;   // naya char → distinct+1

                if (distinct > k) break;            // Step 2: k se zyada → stop
                best = Math.max(best, j - i + 1);   // length update
            }
        }

        return best;
    }
}
