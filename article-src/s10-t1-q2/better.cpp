class Solution {
public:
    int longestOnes(vector<int>& nums, int k) {
        int l = 0, zeros = 0, best = 0;

        for (int r = 0; r < (int)nums.size(); r++) {   // Step 1: r se window badhao
            if (nums[r] == 0) zeros++;                 // zero aaya

            while (zeros > k) {   // Step 2: zyada zeros → left se hatao jab tak valid
                if (nums[l] == 0) zeros--;
                l++;
            }

            best = max(best, r - l + 1);   // Step 3: best update
        }

        return best;
    }
};
