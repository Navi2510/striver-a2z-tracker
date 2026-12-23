import java.util.*;

class Solution {
    private int atMost(int[] nums, int goal) {
        if (goal < 0) return 0;   // atMost(-1) = 0
        int l = 0, sum = 0, cnt = 0;
        for (int r = 0; r < nums.length; r++) {
            sum += nums[r];   // Step 1: r add

            while (sum > goal) sum -= nums[l++];   // Step 2: zyada → left se hatao

            cnt += r - l + 1;   // Step 3: r pe khatam hone wale saare valid
        }

        return cnt;
    }

    public int numSubarraysWithSum(int[] nums, int goal) {
        return atMost(nums, goal) - atMost(nums, goal - 1);   // exactly = atMost(g) - atMost(g-1)
    }
}
