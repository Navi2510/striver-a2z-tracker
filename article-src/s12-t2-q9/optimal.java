import java.util.*;

class Solution {
    public int[][] insert(int[][] intervals, int[] newInterval) {
        List<int[]> res = new ArrayList<>();
        int i = 0, n = intervals.length;
        int s = newInterval[0], e = newInterval[1];

        // Step 1: naye se pehle khatam hone wale → as it is
        while (i < n && intervals[i][1] < s) res.add(intervals[i++]);

        // Step 2: overlap wale → naye me merge
        while (i < n && intervals[i][0] <= e) {
            s = Math.min(s, intervals[i][0]);
            e = Math.max(e, intervals[i][1]);
            i++;
        }
        res.add(new int[] {s, e});

        // Step 3: baaki → as it is
        while (i < n) res.add(intervals[i++]);
        return res.toArray(new int[0][]);
    }
}
