class Solution {
public:
    vector<vector<int>> subsets(vector<int>& nums) {
        int n = nums.size();
        vector<vector<int>> ans;
        for (int mask = 0; mask < (1 << n); mask++) {          // 2^n masks = 2^n subsets
            vector<int> sub;
            for (int i = 0; i < n; i++)
                if (mask >> i & 1) sub.push_back(nums[i]);     // bit i set -> take nums[i]
            ans.push_back(sub);
        }
        return ans;
    }
};
