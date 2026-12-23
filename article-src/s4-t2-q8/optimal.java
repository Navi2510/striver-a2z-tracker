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

        int low = 1, high = st[st.length - 1] - st[0];   // Step 2: distance range 1..(max - min)
        while (low <= high) {
            int mid = low + (high - low) / 2;

            if (canPlace(st, mid, k))

                low = mid + 1;   // Step 3: chalta → bada try
            else
                high = mid - 1;   // fail → chhota
        }

        return high;   // Step 4: last jo chala
    }
}
