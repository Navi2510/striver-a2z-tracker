import java.util.*;

class Solution {
    // returns [value, count] pairs in order of first appearance
    public List<int[]> countFreq(int[] arr) {
        int n = arr.length;
        boolean[] visited = new boolean[n];
        List<int[]> res = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            if (visited[i]) continue;             // already counted
            int cnt = 1;
            for (int j = i + 1; j < n; j++) {
                if (arr[j] == arr[i]) {
                    visited[j] = true;
                    cnt++;
                }
            }
            res.add(new int[]{arr[i], cnt});
        }
        return res;
    }
}
