import java.util.*;

class Solution {
    public int[][] merge(int[][] intervals) {
        int[][] arr = intervals.clone();
        Arrays.sort(arr, (x, y) -> Integer.compare(x[0], y[0]));   // by start
        List<int[]> ans = new ArrayList<>();
        for (int[] cur : arr) {
            if (ans.isEmpty() || cur[0] > ans.get(ans.size() - 1)[1]) {
                ans.add(new int[]{cur[0], cur[1]});       // no overlap: new interval
            } else {
                int[] last = ans.get(ans.size() - 1);
                last[1] = Math.max(last[1], cur[1]);      // overlap: extend the last one
            }
        }
        return ans.toArray(new int[0][]);
    }
}
