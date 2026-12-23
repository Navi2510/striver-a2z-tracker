import java.util.*;

class Solution {
    public int lengthOfLongestSubstring(String s) {
        int[] last = new int[256];   // har char ka last index
        Arrays.fill(last, -1);
        int l = 0, best = 0;

        for (int r = 0; r < s.length(); r++) {   // Step 1: r aage badhao
            char c = s.charAt(r);

            if (last[c] >= l) l = last[c] + 1;   // Step 2: c window me pehle tha → l seedha uske baad (jump)
            last[c] = r;                         // last index update

            best = Math.max(best, r - l + 1);   // Step 3: r - l + 1
        }

        return best;
    }
}
