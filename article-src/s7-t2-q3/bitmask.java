import java.util.*;

class Solution {
    public List<List<Integer>> subsets(int[] nums) {
        int n = nums.length;
        List<List<Integer>> ans = new ArrayList<>();

        for (int mask = 0; mask < (1 << n); mask++) {   // Step 1: 0..2^n-1 har mask = ek subset
            List<Integer> sub = new ArrayList<>();
            for (int i = 0; i < n; i++)

                if ((mask >> i & 1) == 1) sub.add(nums[i]);   // Step 2: bit i set → nums[i] lo (5 = 101 → [1,3])
            ans.add(sub);
        }

        return ans;
    }
}
