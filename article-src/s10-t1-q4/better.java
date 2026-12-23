import java.util.*;

class Solution {
    public int characterReplacement(String s, int k) {
        int[] cnt = new int[26];
        int l = 0, best = 0;
        for (int r = 0; r < s.length(); r++) {
            cnt[s.charAt(r) - 'A']++;   // Step 1: char add
            while (true) {
                int maxf = 0;
                for (int c : cnt) maxf = Math.max(maxf, c);   // window ka asli max frequency
                if ((r - l + 1) - maxf <= k) break;           // valid → shrink band

                cnt[s.charAt(l++) - 'A']--;   // Step 2: invalid → left se hatao
            }

            best = Math.max(best, r - l + 1);   // Step 3: best update
        }

        return best;
    }
}
