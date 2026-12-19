class Solution {
    // how many parts are needed if no part may exceed maxSum
    private int parts(int[] nums, int maxSum) {
        int cnt = 1;
        long cur = 0;
        for (int v : nums) {
            if (cur + v <= maxSum) cur += v;          // fits in the current part
            else { cnt++; cur = v; }                 // open a new part
        }
        return cnt;
    }

    public int splitArray(int[] nums, int k) {

        int maxi = 0, sum = 0;
        for (int v : nums) { maxi = Math.max(maxi, v); sum += v; }
        for (int x = maxi; x <= sum; x++) {
            if (parts(nums, x) <= k) return x;       // first limit that needs at most k parts
        }
        return maxi;
    }
}
