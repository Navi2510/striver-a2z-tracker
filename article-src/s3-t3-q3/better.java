import java.util.*;

class Solution {
    public List<List<Integer>> threeSum(int[] nums) {
        int n = nums.length;
        Set<List<Integer>> st = new HashSet<>();
        for (int i = 0; i < n; i++) {
            Set<Integer> seen = new HashSet<>();          // values between i and j
            for (int j = i + 1; j < n; j++) {
                int third = -(nums[i] + nums[j]);
                if (seen.contains(third)) {
                    List<Integer> t = Arrays.asList(nums[i], nums[j], third);
                    Collections.sort(t);
                    st.add(t);
                }
                seen.add(nums[j]);
            }
        }
        return new ArrayList<>(st);
    }
}
