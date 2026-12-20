import java.util.*;

class Solution {
    public int characterReplacement(String s, int k) {
        int[] cnt = new int[26];
        int l = 0, best = 0;
        for (int r = 0; r < s.length(); r++) {
            cnt[s.charAt(r) - 'A']++;
            while (true) {
                int maxf = 0;
                for (int c : cnt) maxf = Math.max(maxf, c); // true max frequency in the window
                if ((r - l + 1) - maxf <= k) break;
                cnt[s.charAt(l++) - 'A']--;                // shrink
            }
            best = Math.max(best, r - l + 1);
        }
        return best;
    }
}
