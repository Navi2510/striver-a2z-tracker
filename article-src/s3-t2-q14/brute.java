class Solution {
    public int subarraySum(int[] nums, int k) {
        int n = nums.length, cnt = 0;
        for (int i = 0; i < n; i++) {
            int sum = 0;
            for (int j = i; j < n; j++) {
                sum += nums[j];                                // sum of nums[i..j]
                if (sum == k) cnt++;
            }
        }
        return cnt;
    }
}
