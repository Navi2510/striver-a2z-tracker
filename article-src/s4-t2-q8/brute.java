import java.util.*;

class Solution {
    // can we place k cows so every gap is at least dist?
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
        int limit = st[st.length - 1] - st[0];
        for (int d = 1; d <= limit; d++) {
            if (!canPlace(st, d, k)) return d - 1;    // first failure: previous was the max
        }
        return limit;
    }
}
