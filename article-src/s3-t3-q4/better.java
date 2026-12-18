import java.util.*;

class Solution {
    public List<List<Integer>> fourSum(int[] nums, int target) {
        int n = nums.length;
        Set<List<Integer>> st = new HashSet<>();
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                Set<Long> seen = new HashSet<>();        // values between j and k
                for (int k = j + 1; k < n; k++) {
                    long fourth = (long) target - nums[i] - nums[j] - nums[k];
                    if (seen.contains(fourth)) {
                        List<Integer> t = Arrays.asList(nums[i], nums[j], nums[k], (int) fourth);
                        Collections.sort(t);
                        st.add(t);
                    }
                    seen.add((long) nums[k]);
                }
            }
        }
        return new ArrayList<>(st);
    }
}
