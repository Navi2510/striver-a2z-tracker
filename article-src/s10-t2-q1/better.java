import java.util.*;

class Solution {
    public int lengthOfLongestSubstringKDistinct(String s, int k) {
        int[] cnt = new int[256];
        int l = 0, distinct = 0, best = 0;

        for (int r = 0; r < s.length(); r++) {   // Step 1: r ka char add
            if (cnt[s.charAt(r)]++ == 0) distinct++;

            while (distinct > k) {                         // Step 2: zyada distinct → left se hatao
                if (--cnt[s.charAt(l)] == 0) distinct--;   // count 0 → ek distinct kam
                l++;
            }

            best = Math.max(best, r - l + 1);   // Step 3: best
        }

        return best;
    }
}
