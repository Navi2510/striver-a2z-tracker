import java.util.*;

class Solution {
    public int maxMeetings(int[] start, int[] end) {
        int n = start.length;
        Integer[] idx = new Integer[n];
        for (int i = 0; i < n; i++) idx[i] = i;

        // Step 1: jaldi khatam hone wali meeting pehle
        Arrays.sort(idx, (a, b) -> end[a] - end[b]);
        int count = 0, lastEnd = -1;

        // Step 2: jo pichhli ke khatam hone ke baad shuru ho, wo lo
        for (int i : idx) {
            if (start[i] > lastEnd) {
                count++;
                lastEnd = end[i];
            }
        }
        return count;
    }
}
