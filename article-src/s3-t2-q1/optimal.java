import java.util.Arrays;

class Solution {
    public int[] twoSum(int[] nums, int target) {
        int n = nums.length;
        Integer[] idx = new Integer[n];                     // sort indices by value
        for (int i = 0; i < n; i++) idx[i] = i;
        Arrays.sort(idx, (a, b) -> Integer.compare(nums[a], nums[b]));
        int left = 0, right = n - 1;
        while (left < right) {
            int sum = nums[idx[left]] + nums[idx[right]];
            if (sum == target) {
                int a = idx[left], b = idx[right];
                return new int[]{Math.min(a, b), Math.max(a, b)};
            } else if (sum < target) left++;                // need a bigger sum
            else right--;                                   // need a smaller sum
        }
        return new int[]{-1, -1};
    }
}
