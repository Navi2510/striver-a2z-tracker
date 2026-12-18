import java.util.*;

class Solution {
    public List<Integer> findIntersection(int[] a, int[] b) {
        int n = a.length, m = b.length;
        boolean[] vis = new boolean[m];   // b[j] already matched?
        List<Integer> res = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (a[i] == b[j] && !vis[j]) {
                    res.add(a[i]);
                    vis[j] = true;        // use each b[j] only once
                    break;
                }
                if (b[j] > a[i]) break;   // sorted: no match further right
            }
        }
        return res;
    }
}
