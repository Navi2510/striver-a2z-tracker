import java.util.*;

class Solution {
    public List<List<Integer>> fourSum(int[] nums, int target) {
        int n = nums.length;
        Set<List<Integer>> st = new HashSet<>();
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                for (int k = j + 1; k < n; k++)
                    for (int l = k + 1; l < n; l++) {
                        long sum = (long) nums[i] + nums[j] + nums[k] + nums[l];   // long: can overflow int
                        if (sum == target) {
                            List<Integer> t = Arrays.asList(nums[i], nums[j], nums[k], nums[l]);
                            Collections.sort(t);
                            st.add(t);
                        }
                    }
        return new ArrayList<>(st);
    }
}
