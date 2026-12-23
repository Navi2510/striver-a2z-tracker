class Solution {
public:
    int maxProduct(vector<int>& nums) {
        int maxEnd = nums[0], minEnd = nums[0], ans = nums[0];   // Step 1: yahan khatam hone wala max aur min
        for (int i = 1; i < nums.size(); i++) {
            int x = nums[i];

            if (x < 0) swap(maxEnd, minEnd);   // Step 2: negative → max aur min swap (chhota × negative = bada)
            maxEnd = max(x, maxEnd * x);       // best: akela x ya pichhla × x
            minEnd = min(x, minEnd * x);       // worst bhi rakho, aage negative aaye to kaam aayega

            ans = max(ans, maxEnd);   // Step 3: answer update
        }

        return ans;
    }
};
