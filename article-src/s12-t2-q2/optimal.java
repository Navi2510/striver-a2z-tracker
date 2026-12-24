import java.util.*;

class Solution {
    public boolean canJump(int[] nums) {
        int maxReach = 0;   // ab tak ka sabse door pahunch

        for (int i = 0; i < nums.length; i++) {
            // Step 1: i tak pahunch hi nahi sakte → fail
            if (i > maxReach) return false;

            // Step 2: i se kitna door ja sakte, update
            maxReach = Math.max(maxReach, i + nums[i]);
        }
        return true;
    }
}
