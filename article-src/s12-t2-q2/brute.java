import java.util.*;

class Solution {
    public boolean canJump(int[] nums) {
        int n = nums.length;
        boolean[] reach = new boolean[n];   // reach[i] = i tak pahunch sakte?
        reach[0] = true;

        // Step 1: har reachable index se aage ke saare index mark karo
        for (int i = 0; i < n; i++) {
            if (!reach[i]) continue;
            for (int j = i + 1; j <= Math.min(n - 1, i + nums[i]); j++) reach[j] = true;
        }

        // Step 2: last index mark hua?
        return reach[n - 1];
    }
}
