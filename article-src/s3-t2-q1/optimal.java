import java.util.Arrays;

class Solution {
    public int[] twoSum(int[] nums, int target) {
        int n = nums.length;
        Integer[] idx = new Integer[n];

        for (int i = 0; i < n; i++) idx[i] = i;   // Step 1: indices ko value ke hisaab se sort (original index bacha rahe)
        Arrays.sort(idx, (a, b) -> Integer.compare(nums[a], nums[b]));

        int left = 0, right = n - 1;   // Step 2: dono ends pe pointer
        while (left < right) {
            int sum = nums[idx[left]] + nums[idx[right]];   // chhota + bada
            if (sum == target) {                            // mila → original indices
                int a = idx[left], b = idx[right];
                return new int[] {Math.min(a, b), Math.max(a, b)};
            } else if (sum < target)
                left++;   // sum kam → bada chahiye → left aage
            else
                right--;   // sum zyada → chhota chahiye → right peeche
        }

        return new int[] {-1, -1};
    }
}
