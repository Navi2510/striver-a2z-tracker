import java.util.*;

class Solution {
    public int[][] insert(int[][] intervals, int[] newInterval) {
        // Step 1: naya interval list me daalo aur start se sort
        List<int[]> all = new ArrayList<>(Arrays.asList(intervals));
        all.add(newInterval);
        all.sort((a, b) -> a[0] - b[0]);

        // Step 2: merge intervals jaisa hi merge
        List<int[]> res = new ArrayList<>();
        for (int[] cur : all) {
            if (res.isEmpty() || res.get(res.size() - 1)[1] < cur[0]) {
                res.add(new int[] {cur[0], cur[1]});   // overlap nahi
            } else {
                int[] last = res.get(res.size() - 1);
                last[1] = Math.max(last[1], cur[1]);   // overlap → end badhao
            }
        }
        return res.toArray(new int[0][]);
    }
}
