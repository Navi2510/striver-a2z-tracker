import java.util.*;

class Solution {
    public List<Integer> findUnion(int[] a, int[] b) {
        int n = a.length, m = b.length;
        int i = 0, j = 0;
        List<Integer> res = new ArrayList<>();
        while (i < n && j < m) {
            if (a[i] <= b[j]) {           // take the smaller (a wins ties)
                if (res.isEmpty() || res.get(res.size() - 1) != a[i]) res.add(a[i]);
                i++;
            } else {
                if (res.isEmpty() || res.get(res.size() - 1) != b[j]) res.add(b[j]);
                j++;
            }
        }
        while (i < n) {                   // leftovers of a
            if (res.isEmpty() || res.get(res.size() - 1) != a[i]) res.add(a[i]);
            i++;
        }
        while (j < m) {                   // leftovers of b
            if (res.isEmpty() || res.get(res.size() - 1) != b[j]) res.add(b[j]);
            j++;
        }
        return res;
    }
}
