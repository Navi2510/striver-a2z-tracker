import java.util.*;

class Solution {
    public int lengthOfLongestSubstringKDistinct(String s, int k) {
        int n = s.length(), best = 0;
        for (int i = 0; i < n; i++) {
            int[] cnt = new int[256];
            int distinct = 0;
            for (int j = i; j < n; j++) {
                if (cnt[s.charAt(j)]++ == 0) distinct++;
                if (distinct > k) break;
                best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }
}
