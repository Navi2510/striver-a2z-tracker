import java.util.*;

class Solution {
    public int lengthOfLongestSubstring(String s) {
        int[] last = new int[256];                         // last index where each char was seen
        Arrays.fill(last, -1);
        int l = 0, best = 0;
        for (int r = 0; r < s.length(); r++) {
            char c = s.charAt(r);
            if (last[c] >= l) l = last[c] + 1;             // jump l past the previous copy of c
            last[c] = r;
            best = Math.max(best, r - l + 1);
        }
        return best;
    }
}
