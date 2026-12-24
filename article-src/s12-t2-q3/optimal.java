import java.util.*;

class Solution {
    public int jump(int[] nums) {
        int jumps = 0, l = 0, r = 0;   // [l, r] = abhi ke jumps me pahunchne wale index

        // Step 1: jab tak range last index tak na pahunche
        while (r < nums.length - 1) {
            // Step 2: is range se agla sabse door kahan tak
            int farthest = 0;
            for (int i = l; i <= r; i++) farthest = Math.max(farthest, i + nums[i]);

            // Step 3: agli range, ek jump aur
            l = r + 1;
            r = farthest;
            jumps++;
        }
        return jumps;
    }
}
