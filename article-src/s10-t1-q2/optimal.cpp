class Solution {
public:
    int longestOnes(vector<int>& nums, int k) {
        int l = 0, zeros = 0, best = 0;

        for (int r = 0; r < (int)nums.size(); r++) {   // Step 1: r se window badhao
            if (nums[r] == 0) zeros++;                 // zero aaya

            if (zeros > k) {   // Step 2: invalid → l sirf ek step (window best se chhoti nahi hoti)
                if (nums[l] == 0) zeros--;
                l++;
            }

            if (zeros <= k) best = max(best, r - l + 1);   // Step 3: valid ho tabhi best
        }

        return best;
    }
};
