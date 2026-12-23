class Solution {
    public int maxSubArray(int[] nums) {
        long sum = 0, maxi = Long.MIN_VALUE;   // Step 1: chalta sum aur best
        for (int x : nums) {
            sum += x;                     // Step 2: current subarray me add
            maxi = Math.max(maxi, sum);   // best update (reset se pehle → all-negative case)

            if (sum < 0) sum = 0;   // Step 3: negative sum aage nuksaan karega → chhod do
        }

        return (int) maxi;
    }
}
