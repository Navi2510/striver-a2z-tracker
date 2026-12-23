import java.util.*;

class Solution {
    public int[][] merge(int[][] intervals) {
        int[][] arr = intervals.clone();

        Arrays.sort(arr, (x, y) -> Integer.compare(x[0], y[0]));   // Step 1: start se sort
        List<int[]> ans = new ArrayList<>();
        for (int[] cur : arr) {
            // Step 2: last merged ke end se baad start → overlap nahi
            if (ans.isEmpty() || cur[0] > ans.get(ans.size() - 1)[1]) {
                ans.add(new int[] {cur[0], cur[1]});   // naya interval
            } else {
                int[] last = ans.get(ans.size() - 1);
                last[1] = Math.max(last[1], cur[1]);   // overlap → last ka end badhao: max(3,6) = 6
            }
        }

        return ans.toArray(new int[0][]);
    }
}
