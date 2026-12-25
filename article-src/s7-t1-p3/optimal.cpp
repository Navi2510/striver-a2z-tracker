class Solution {
public:
    vector<vector<int>> permute(vector<int>& nums) {
        vector<vector<int>> ans;
        solve(0, nums, ans);
        return ans;
    }

    void solve(int ind, vector<int>& nums, vector<vector<int>>& ans) {
        // Step 1: base case → har position decide ho gayi, array khud ek permutation hai
        if (ind == (int)nums.size()) {
            ans.push_back(nums);
            return;
        }

        // Step 2: position ind pe baari-baari har element (ind se aage wala) laao
        for (int i = ind; i < (int)nums.size(); i++) {
            swap(nums[ind], nums[i]);
            solve(ind + 1, nums, ans);

            // Step 3: backtrack → wapas swap karke array pehle jaisa
            swap(nums[ind], nums[i]);
        }
    }
};
