import java.util.*;

class Solution {
    public int[][] merge(int[][] intervals) {
        int n = intervals.length;
        int[][] arr = intervals.clone();
        Arrays.sort(arr, (x, y) -> x[0] != y[0] ? Integer.compare(x[0], y[0]) : Integer.compare(x[1], y[1]));   // Step 1: start se sort
        List<int[]> ans = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            int start = arr[i][0], end = arr[i][1];   // Step 2: is interval se naya merge shuru
            if (!ans.isEmpty() && end <= ans.get(ans.size() - 1)[1]) continue;   // pichhle merged me already covered → skip
            for (int j = i + 1; j < n; j++) {
                if (arr[j][0] <= end) end = Math.max(end, arr[j][1]);   // aage wala overlap → end badhao
                else break;
            }
            ans.add(new int[]{start, end});   // Step 3: merged interval save
        }
        return ans.toArray(new int[0][]);
    }
}
