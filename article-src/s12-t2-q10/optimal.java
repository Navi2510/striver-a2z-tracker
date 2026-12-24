import java.util.*;

class Solution {
    public int[][] merge(int[][] intervals) {
        // Step 1: start se sort
        int[][] a = intervals.clone();
        Arrays.sort(a, (x, y) -> x[0] - y[0]);
        List<int[]> res = new ArrayList<>();

        // Step 2: ek pass → last se overlap ho to jodo, warna naya
        for (int[] cur : a) {
            if (res.isEmpty() || res.get(res.size() - 1)[1] < cur[0]) {
                res.add(new int[] {cur[0], cur[1]});
            } else {
                int[] last = res.get(res.size() - 1);
                last[1] = Math.max(last[1], cur[1]);
            }
        }
        return res.toArray(new int[0][]);
    }
}
