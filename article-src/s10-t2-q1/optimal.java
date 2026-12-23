import java.util.*;

class Solution {
    public int lengthOfLongestSubstringKDistinct(String s, int k) {
        int[] cnt = new int[256];
        int l = 0, distinct = 0, best = 0;

        for (int r = 0; r < s.length(); r++) {   // Step 1: r ka char add
            if (cnt[s.charAt(r)]++ == 0) distinct++;

            if (distinct > k) {                            // Step 2: invalid → l ek step (length kabhi nahi ghatti)
                if (--cnt[s.charAt(l)] == 0) distinct--;   // count 0 → distinct kam
                l++;
            }

            if (distinct <= k) best = Math.max(best, r - l + 1);   // Step 3: valid ho tabhi best
        }

        return best;
    }
}
