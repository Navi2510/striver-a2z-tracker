import java.util.*;

class Solution {
    public List<Integer> findIntersection(int[] a, int[] b) {
        int i = 0, j = 0;
        List<Integer> res = new ArrayList<>();
        while (i < a.length && j < b.length) {
            if (a[i] < b[j]) {
                i++;                      // a[i] too small to match
            } else if (b[j] < a[i]) {
                j++;                      // b[j] too small to match
            } else {
                res.add(a[i]);            // equal: common element
                i++;
                j++;
            }
        }
        return res;
    }
}
