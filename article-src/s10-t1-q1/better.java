import java.util.*;

class Solution {
    public int lengthOfLongestSubstring(String s) {
        int[] cnt = new int[256];   // window [l..r] me counts
        int l = 0, best = 0;

        for (int r = 0; r < s.length(); r++) {   // Step 1: r se window badhao
            char c = s.charAt(r);
            cnt[c]++;   // naya char add

            while (cnt[c] > 1) cnt[s.charAt(l++)]--;   // Step 2: repeat → left se hatao jab tak c unique na ho

            best = Math.max(best, r - l + 1);   // Step 3: best update
        }

        return best;
    }
}
