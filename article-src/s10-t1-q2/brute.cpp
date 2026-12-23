class Solution {
public:
    int longestOnes(vector<int>& nums, int k) {
        int n = nums.size(), best = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            int zeros = 0;
            for (int j = i; j < n; j++) {
                if (nums[j] == 0) zeros++;   // zero gino

                if (zeros > k) break;          // Step 2: k se zyada zero → stop
                best = max(best, j - i + 1);   // length update
            }
        }

        return best;
    }
};
