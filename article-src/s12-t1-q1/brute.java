import java.util.*;

class Solution {
    public int findContentChildren(int[] g, int[] s) {
        // Step 1: bachche chhote greed se pehle
        Arrays.sort(g);
        boolean[] used = new boolean[s.length];
        int count = 0;

        // Step 2: har bachche ke liye sabse chhota fit cookie dhoondo
        for (int greed : g) {
            int best = -1;
            for (int j = 0; j < s.length; j++) {
                if (!used[j] && s[j] >= greed && (best == -1 || s[j] < s[best])) best = j;   // chhota par kaafi
            }

            // Step 3: mila to use karo
            if (best != -1) {
                used[best] = true;
                count++;
            }
        }
        return count;
    }
}
