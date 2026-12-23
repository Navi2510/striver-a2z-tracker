class Solution {
public:
    void solve(int i, vector<int>& nums, vector<int>& cur, vector<vector<int>>& ans) {
        if (i == (int)nums.size()) {   // base case: sab decide → subset save
            ans.push_back(cur);
            return;
        }

        cur.push_back(nums[i]);   // Step 1: pick nums[i]
        solve(i + 1, nums, cur, ans);
        cur.pop_back();   // undo pick

        solve(i + 1, nums, cur, ans);   // Step 2: not pick
    }

    vector<vector<int>> subsets(vector<int>& nums) {
        vector<vector<int>> ans;
        vector<int> cur;
        solve(0, nums, cur, ans);
        return ans;
    }
};
