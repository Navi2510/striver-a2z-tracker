class Solution {
public:
    void solve(int i, vector<int>& nums, vector<int>& cur, vector<vector<int>>& ans) {
        if (i == (int)nums.size()) { ans.push_back(cur); return; }   // one subset ready
        cur.push_back(nums[i]);                                // pick nums[i]
        solve(i + 1, nums, cur, ans);
        cur.pop_back();                                        // undo the pick
        solve(i + 1, nums, cur, ans);                          // not pick nums[i]
    }
    vector<vector<int>> subsets(vector<int>& nums) {
        vector<vector<int>> ans;
        vector<int> cur;
        solve(0, nums, cur, ans);
        return ans;
    }
};
