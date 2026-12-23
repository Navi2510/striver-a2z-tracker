import java.util.*;

class Solution {
    public List<Integer> leaders(int[] arr) {
        List<Integer> res = new ArrayList<>();
        int n = arr.length;

        for (int i = 0; i < n; i++) {   // Step 1: har element
            boolean leader = true;

            for (int j = i + 1; j < n; j++) {   // Step 2: right me koi bada hai?
                if (arr[j] > arr[i]) {
                    leader = false;
                    break;
                }
            }

            if (leader) res.add(arr[i]);   // koi bada nahi → leader
        }

        return res;
    }
}
