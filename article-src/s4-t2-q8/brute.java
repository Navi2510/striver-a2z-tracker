import java.util.*;

class Solution {
    private boolean canPlace(int[] st, int dist, int k) {
        int cows = 1, last = st[0];   // pehli cow pehle stall pe
        for (int i = 1; i < st.length; i++) {
            if (st[i] - last >= dist) {   // kam se kam dist door → yahan cow
                cows++;
                last = st[i];
            }

            if (cows >= k) return true;   // saari cows lag gayi
        }

        return cows >= k;
    }

    public int aggressiveCows(int[] stalls, int k) {
        int[] st = stalls.clone();

        Arrays.sort(st);   // Step 1: stalls sort
        int limit = st[st.length - 1] - st[0];

        for (int d = 1; d <= limit; d++) {           // Step 2: distance 1 se badhao
            if (!canPlace(st, d, k)) return d - 1;   // pehla fail → usse pichhla max
        }

        return limit;
    }
}
