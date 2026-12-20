import java.util.*;

class Solution {
    public int lengthOfLongestSubstringKDistinct(String s, int k) {
        int[] cnt = new int[256];
        int l = 0, distinct = 0, best = 0;
        for (int r = 0; r < s.length(); r++) {
            if (cnt[s.charAt(r)]++ == 0) distinct++;
            while (distinct > k) {                         // shrink until at most k distinct
                if (--cnt[s.charAt(l)] == 0) distinct--;
                l++;
            }
            best = Math.max(best, r - l + 1);
        }
        return best;
    }
}
