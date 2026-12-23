import java.util.*;

class Solution {
    public List<Integer> findUnion(int[] a, int[] b) {
        int n = a.length, m = b.length;

        int i = 0, j = 0;   // Step 1: i a pe, j b pe
        List<Integer> res = new ArrayList<>();

        while (i < n && j < m) {   // Step 2: dono me element bache
            if (a[i] <= b[j]) {    // chhota lo (tie pe a)
                // last added ke equal nahi tabhi add (duplicate skip)
                if (res.isEmpty() || res.get(res.size() - 1) != a[i]) res.add(a[i]);
                i++;
            } else {
                if (res.isEmpty() || res.get(res.size() - 1) != b[j]) res.add(b[j]);
                j++;
            }
        }

        while (i < n) {   // Step 3: a ke bache hue
            if (res.isEmpty() || res.get(res.size() - 1) != a[i]) res.add(a[i]);
            i++;
        }
        while (j < m) {   // b ke bache hue
            if (res.isEmpty() || res.get(res.size() - 1) != b[j]) res.add(b[j]);
            j++;
        }

        return res;
    }
}
