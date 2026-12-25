class Solution {
public:
    vector<vector<int>> permute(vector<int>& nums) {
        vector<vector<int>> ans;
        vector<int> ds;
        vector<bool> freq(nums.size(), false);   // freq[i] = nums[i] ds me liya hua hai?
        solve(nums, ds, freq, ans);
        return ans;
    }

    void solve(vector<int>& nums, vector<int>& ds, vector<bool>& freq, vector<vector<int>>& ans) {
        // Step 1: base case → ds me saare n elements aa gaye = ek permutation
        if (ds.size() == nums.size()) {
            ans.push_back(ds);
            return;
        }

        // Step 2: har index try karo jo abhi tak nahi liya
        for (int i = 0; i < (int)nums.size(); i++) {
            if (!freq[i]) {
                freq[i] = true;   // mark: liya
                ds.push_back(nums[i]);
                solve(nums, ds, freq, ans);

                // Step 3: backtrack → hatao aur unmark, taaki agla i try ho sake
                ds.pop_back();
                freq[i] = false;
            }
        }
    }
};
