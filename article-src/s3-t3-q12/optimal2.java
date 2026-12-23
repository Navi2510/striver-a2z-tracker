class Solution {
    public int maxProduct(int[] nums) {
        int maxEnd = nums[0], minEnd = nums[0], ans = nums[0];   // Step 1: yahan khatam hone wala max aur min
        for (int i = 1; i < nums.length; i++) {
            int x = nums[i];

            if (x < 0) {          // Step 2: negative → max aur min swap (chhota × negative = bada)
                int t = maxEnd;   // best: akela x ya pichhla × x
                maxEnd = minEnd;
                minEnd = t;
            }

            maxEnd = Math.max(x, maxEnd * x);
            minEnd = Math.min(x, minEnd * x);   // worst bhi rakho, aage negative aaye to kaam aayega

            ans = Math.max(ans, maxEnd);   // Step 3: answer update
        }

        return ans;
    }
}
