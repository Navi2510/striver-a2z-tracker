import java.util.*;

class Solution {
    public List<List<Integer>> fourSum(int[] nums, int target) {
        int n = nums.length;
        Set<List<Integer>> st = new HashSet<>();

        for (int i = 0; i < n; i++) {   // Step 1: pehle do fix
            for (int j = i + 1; j < n; j++) {
                Set<Long> seen = new HashSet<>();   // j aur k ke beech ki values
                for (int k = j + 1; k < n; k++) {
                    // Step 2: chautha = target - teeno
                    long fourth = (long) target - nums[i] - nums[j] - nums[k];
                    if (seen.contains(fourth)) {   // beech me mila → quadruplet
                        List<Integer> t = Arrays.asList(nums[i], nums[j], nums[k], (int) fourth);
                        Collections.sort(t);
                        st.add(t);
                    }

                    seen.add((long) nums[k]);   // k ko set me
                }
            }
        }

        return new ArrayList<>(st);
    }
}
