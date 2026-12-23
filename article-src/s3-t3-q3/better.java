import java.util.*;

class Solution {
    public List<List<Integer>> threeSum(int[] nums) {
        int n = nums.length;
        Set<List<Integer>> st = new HashSet<>();

        for (int i = 0; i < n; i++) {              // Step 1: pehla element fix
            Set<Integer> seen = new HashSet<>();   // i aur j ke beech ki values
            for (int j = i + 1; j < n; j++) {
                int third = -(nums[i] + nums[j]);   // Step 2: teesra = -(a + b)
                if (seen.contains(third)) {         // beech me mila → triplet
                    List<Integer> t = Arrays.asList(nums[i], nums[j], third);
                    Collections.sort(t);
                    st.add(t);
                }

                seen.add(nums[j]);   // j ko set me daalo
            }
        }

        return new ArrayList<>(st);
    }
}
