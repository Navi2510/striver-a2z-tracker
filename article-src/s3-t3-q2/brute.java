import java.util.*;

class Solution {
    public List<Integer> majorityElement(int[] nums) {
        int n = nums.length;
        List<Integer> ls = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            if (ls.contains(nums[i])) continue;   // already answer me hai
            int cnt = 0;
            for (int j = 0; j < n; j++) {
                if (nums[j] == nums[i]) cnt++;   // Step 1: poore array me gino
            }

            if (cnt > n / 3) ls.add(nums[i]);   // Step 2: n/3 se zyada → answer
            if (ls.size() == 2) break;          // max 2 hi ho sakte
        }

        Collections.sort(ls);
        return ls;
    }
}
