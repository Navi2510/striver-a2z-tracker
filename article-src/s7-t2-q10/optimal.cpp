class Solution {
public:
    void solve(int start, vector<int>& nums, vector<int>& cur, vector<vector<int>>& ans) {
        ans.push_back(cur);                                    // every node of the tree is a subset
        for (int i = start; i < (int)nums.size(); i++) {
            if (i > start && nums[i] == nums[i - 1]) continue; // same value at this position -> skip
            cur.push_back(nums[i]);
            solve(i + 1, nums, cur, ans);
            cur.pop_back();
        }
    }
    vector<vector<int>> subsetsWithDup(vector<int>& nums) {
        sort(nums.begin(), nums.end());
        vector<vector<int>> ans;
        vector<int> cur;
        solve(0, nums, cur, ans);
        return ans;
    }
};
