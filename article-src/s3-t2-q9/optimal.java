import java.util.*;

class Solution {
    public List<Integer> leaders(int[] arr) {
        List<Integer> res = new ArrayList<>();
        int maxi = Integer.MIN_VALUE;                          // max of everything to the right
        for (int i = arr.length - 1; i >= 0; i--) {
            if (arr[i] >= maxi) res.add(arr[i]);               // nothing on the right is bigger
            maxi = Math.max(maxi, arr[i]);
        }
        Collections.reverse(res);                              // back to left-to-right order
        return res;
    }
}
