import java.util.*;

class Solution {
    private boolean canPlace(int[] st, int dist, int k) {
        int cows = 1, last = st[0];
        for (int i = 1; i < st.length; i++) {
            if (st[i] - last >= dist) { cows++; last = st[i]; }
            if (cows >= k) return true;
        }
        return cows >= k;
    }

    public int aggressiveCows(int[] stalls, int k) {
        int[] st = stalls.clone();
        Arrays.sort(st);
        int low = 1, high = st[st.length - 1] - st[0];
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (canPlace(st, mid, k)) low = mid + 1;  // works: try a bigger distance
            else high = mid - 1;
        }
        return high;                                  // last distance that worked
    }
}
