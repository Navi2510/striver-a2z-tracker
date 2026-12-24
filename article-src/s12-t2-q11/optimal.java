import java.util.*;

class Solution {
    public int eraseOverlapIntervals(int[][] intervals) {
        // Step 1: jaldi khatam hone wala pehle
        int[][] a = intervals.clone();
        Arrays.sort(a, (x, y) -> Integer.compare(x[1], y[1]));
        int keep = 1, lastEnd = a[0][1];

        // Step 2: jo lastEnd ke baad shuru ho, rakho
        for (int i = 1; i < a.length; i++) {
            if (a[i][0] >= lastEnd) {   // chhoona allowed
                keep++;
                lastEnd = a[i][1];
            }
        }

        // Step 3: baaki hatane padenge
        return a.length - keep;
    }
}
