class Solution {
public:
    void solve(int start, vector<int>& nums, vector<int>& cur, vector<vector<int>>& ans) {
        ans.push_back(cur);   // Step 1: har node ek subset → save

        for (int i = start; i < (int)nums.size(); i++) {         // Step 2: agla element chuno
            if (i > start && nums[i] == nums[i - 1]) continue;   // same level pe same value → skip
            cur.push_back(nums[i]);
            solve(i + 1, nums, cur, ans);   // lo aur aage
            cur.pop_back();                 // undo
        }
    }

    vector<vector<int>> subsetsWithDup(vector<int>& nums) {
        sort(nums.begin(), nums.end());   // pehle sort
        vector<vector<int>> ans;
        vector<int> cur;
        solve(0, nums, cur, ans);
        return ans;
    }
};
