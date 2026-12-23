import java.util.*;

class Solution {
    public int characterReplacement(String s, int k) {
        int[] cnt = new int[26];

        int l = 0, maxf = 0, best = 0;   // Step 1: char add; maxf kabhi kam nahi karte
        for (int r = 0; r < s.length(); r++) {
            maxf = Math.max(maxf, ++cnt[s.charAt(r) - 'A']);

            if ((r - l + 1) - maxf > k) {   // Step 2: invalid → l ek step
                cnt[s.charAt(l) - 'A']--;
                l++;
            }

            best = Math.max(best, r - l + 1);   // Step 3: best update
        }

        return best;
    }
}
