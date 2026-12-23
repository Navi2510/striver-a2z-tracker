import java.util.*;

class Solution {
    private int atMost(int[] nums, int k) {
        Map<Integer, Integer> freq = new HashMap<>();
        int l = 0, cnt = 0;
        for (int r = 0; r < nums.length; r++) {
            freq.merge(nums[r], 1, Integer::sum);   // Step 1: r add

            while (freq.size() > k) {   // Step 2: k se zyada distinct → left se hatao
                freq.merge(nums[l], -1, Integer::sum);
                if (freq.get(nums[l]) == 0) freq.remove(nums[l]);   // count 0 → value gayab
                l++;
            }

            cnt += r - l + 1;   // Step 3: r pe khatam hone wale valid
        }

        return cnt;
    }

    public int subarraysWithKDistinct(int[] nums, int k) {
        return atMost(nums, k) - atMost(nums, k - 1);   // exactly = atMost(k) - atMost(k-1)
    }
}
