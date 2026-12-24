import java.util.*;

class Solution {
    public int[] jobSequencing(int[] deadline, int[] profit) {
        int n = deadline.length, maxD = 0;
        Integer[] idx = new Integer[n];
        for (int i = 0; i < n; i++) {
            idx[i] = i;
            maxD = Math.max(maxD, deadline[i]);
        }

        // Step 1: zyada profit wala job pehle
        Arrays.sort(idx, (a, b) -> profit[b] - profit[a]);
        boolean[] slot = new boolean[maxD + 1];   // slot[t] = din t bhara hai?
        int count = 0, total = 0;

        // Step 2: job ko deadline wale din ya usse pehle ke sabse aakhri khaali din pe rakho
        for (int i : idx) {
            for (int t = deadline[i]; t >= 1; t--) {
                if (!slot[t]) {
                    slot[t] = true;
                    count++;
                    total += profit[i];
                    break;
                }
            }
        }
        return new int[] {count, total};
    }
}
