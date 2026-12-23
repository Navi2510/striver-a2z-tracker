import java.util.*;

class Solution {
    public List<List<Integer>> fourSum(int[] nums, int target) {
        int n = nums.length;
        Set<List<Integer>> st = new HashSet<>();

        for (int i = 0; i < n; i++)   // Step 1: har 4-tuple
            for (int j = i + 1; j < n; j++)
                for (int k = j + 1; k < n; k++)
                    for (int l = k + 1; l < n; l++) {
                        // long: 4 bade ints overflow kar sakte
                        long sum = (long) nums[i] + nums[j] + nums[k] + nums[l];

                        if (sum == target) {   // Step 2: mila → sorted karke set me
                            List<Integer> t = Arrays.asList(nums[i], nums[j], nums[k], nums[l]);
                            Collections.sort(t);
                            st.add(t);
                        }
                    }
        return new ArrayList<>(st);
    }
}
