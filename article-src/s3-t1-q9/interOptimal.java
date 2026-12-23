import java.util.*;

class Solution {
    public List<Integer> findIntersection(int[] a, int[] b) {
        int i = 0, j = 0;   // Step 1: dono ke start pe
        List<Integer> res = new ArrayList<>();
        while (i < a.length && j < b.length) {
            if (a[i] < b[j]) {   // Step 2: a[i] chhota → match nahi ho sakta → i++
                i++;
            } else if (b[j] < a[i]) {   // b[j] chhota → j++
                j++;
            } else {
                res.add(a[i]);   // equal → common, dono aage
                i++;
                j++;
            }
        }

        return res;
    }
}
