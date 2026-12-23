import java.util.*;

class Solution {
    public int numSubarraysWithSum(int[] nums, int goal) {
        int n = nums.length, cnt = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            int sum = 0;
            for (int j = i; j < n; j++) {
                sum += nums[j];

                if (sum == goal)

                    cnt++;   // Step 2: goal → count
                else if (sum > goal)
                    break;   // 0/1 hai: sum wapas kam nahi hoga
            }
        }

        return cnt;
    }
}
