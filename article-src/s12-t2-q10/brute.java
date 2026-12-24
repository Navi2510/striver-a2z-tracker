import java.util.*;

class Solution {
    public int[][] merge(int[][] intervals) {
        int n = intervals.length;

        // Step 1: start se sort
        int[][] a = intervals.clone();
        Arrays.sort(a, (x, y) -> x[0] - y[0]);
        List<int[]> res = new ArrayList<>();

        for (int i = 0; i < n; i++) {
            int s = a[i][0], e = a[i][1];

            // Step 2: pichhle merged ke andar hai → skip
            if (!res.isEmpty() && e <= res.get(res.size() - 1)[1]) continue;

            // Step 3: aage ke saare overlapping dhoondo aur end badhao
            for (int j = i + 1; j < n; j++) {
                if (a[j][0] <= e) e = Math.max(e, a[j][1]);
                else break;
            }
            res.add(new int[] {s, e});
        }
        return res.toArray(new int[0][]);
    }
}
