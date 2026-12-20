import java.util.*;

class Solution {
    public List<List<Integer>> subsets(int[] nums) {
        int n = nums.length;
        List<List<Integer>> ans = new ArrayList<>();
        for (int mask = 0; mask < (1 << n); mask++) {          // 2^n masks = 2^n subsets
            List<Integer> sub = new ArrayList<>();
            for (int i = 0; i < n; i++)
                if ((mask >> i & 1) == 1) sub.add(nums[i]);    // bit i set -> take nums[i]
            ans.add(sub);
        }
        return ans;
    }
}
