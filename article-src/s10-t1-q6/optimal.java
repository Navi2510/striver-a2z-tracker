import java.util.*;

class Solution {
    private int atMost(int[] nums, int k) {
        if (k < 0) return 0;   // atMost(-1) = 0
        int l = 0, odd = 0, cnt = 0;
        for (int r = 0; r < nums.length; r++) {
            odd += nums[r] % 2;   // Step 1: odd = 1, even = 0

            while (odd > k) odd -= nums[l++] % 2;   // Step 2: zyada odd → left se hatao

            cnt += r - l + 1;   // Step 3: r pe khatam hone wale valid
        }

        return cnt;
    }

    public int numberOfSubarrays(int[] nums, int k) {
        return atMost(nums, k) - atMost(nums, k - 1);   // exactly = atMost(k) - atMost(k-1)
    }
}
