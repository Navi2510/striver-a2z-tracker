class Solution {
public:
    vector<vector<int>> subsets(vector<int>& nums) {
        int n = nums.size();
        vector<vector<int>> ans;

        for (int mask = 0; mask < (1 << n); mask++) {   // Step 1: 0..2^n-1 har mask = ek subset
            vector<int> sub;
            for (int i = 0; i < n; i++)

                if (mask >> i & 1) sub.push_back(nums[i]);   // Step 2: bit i set → nums[i] lo (5 = 101 → [1,3])
            ans.push_back(sub);
        }

        return ans;
    }
};
