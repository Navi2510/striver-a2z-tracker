class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        int n = nums.size();

        for (int i = 0; i < n; i++) {   // Step 1: har i

            for (int j = i + 1; j < n; j++) {                     // Step 2: uske baad wala har j (har pair ek baar)
                if (nums[i] + nums[j] == target) return {i, j};   // sum mila → indices return
            }
        }

        return {-1, -1};
    }
};
