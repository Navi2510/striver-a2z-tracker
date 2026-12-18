import java.util.*;

class Solution {
    public List<Integer> leaders(int[] arr) {
        List<Integer> res = new ArrayList<>();
        int n = arr.length;
        for (int i = 0; i < n; i++) {
            boolean leader = true;
            for (int j = i + 1; j < n; j++) {
                if (arr[j] > arr[i]) {                         // someone on the right is bigger
                    leader = false;
                    break;
                }
            }
            if (leader) res.add(arr[i]);
        }
        return res;
    }
}
