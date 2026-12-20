class Solution {
public:
    void solve(int i, vector<int>& nums, vector<int>& cur, set<vector<int>>& seen) {
        if (i == (int)nums.size()) { seen.insert(cur); return; }   // set drops repeats
        cur.push_back(nums[i]);
        solve(i + 1, nums, cur, seen);
        cur.pop_back();
        solve(i + 1, nums, cur, seen);
    }
    vector<vector<int>> subsetsWithDup(vector<int>& nums) {
        sort(nums.begin(), nums.end());                        // same subset -> same list
        set<vector<int>> seen;
        vector<int> cur;
        solve(0, nums, cur, seen);
        return vector<vector<int>>(seen.begin(), seen.end());
    }
};
