import java.util.*;

class Solution {
    public int lengthOfLongestSubstring(String s) {
        int[] cnt = new int[256];                          // counts inside the window [l..r]
        int l = 0, best = 0;
        for (int r = 0; r < s.length(); r++) {
            char c = s.charAt(r);
            cnt[c]++;
            while (cnt[c] > 1) cnt[s.charAt(l++)]--;       // shrink until c is unique again
            best = Math.max(best, r - l + 1);
        }
        return best;
    }
}
