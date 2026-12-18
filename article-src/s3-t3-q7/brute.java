import java.util.*;

class Solution {
    public int[][] merge(int[][] intervals) {
        int n = intervals.length;
        int[][] arr = intervals.clone();
        Arrays.sort(arr, (x, y) -> x[0] != y[0] ? Integer.compare(x[0], y[0]) : Integer.compare(x[1], y[1]));
        List<int[]> ans = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            int start = arr[i][0], end = arr[i][1];
            if (!ans.isEmpty() && end <= ans.get(ans.size() - 1)[1]) continue;   // already covered
            for (int j = i + 1; j < n; j++) {
                if (arr[j][0] <= end) end = Math.max(end, arr[j][1]);          // overlaps: extend
                else break;
            }
            ans.add(new int[]{start, end});
        }
        return ans.toArray(new int[0][]);
    }
}
