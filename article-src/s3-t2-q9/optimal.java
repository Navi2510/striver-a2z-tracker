import java.util.*;

class Solution {
    public List<Integer> leaders(int[] arr) {
        List<Integer> res = new ArrayList<>();
        int maxi = Integer.MIN_VALUE;   // right side ka max

        for (int i = arr.length - 1; i >= 0; i--) {   // Step 1: right se chalo

            if (arr[i] >= maxi) res.add(arr[i]);   // Step 2: right me sab se bada/equal → leader
            maxi = Math.max(maxi, arr[i]);         // max update
        }

        Collections.reverse(res);   // Step 3: left-to-right order me
        return res;
    }
}
