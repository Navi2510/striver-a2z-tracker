class Solution {
public:
    void solve(int i, vector<int>& nums, vector<int>& cur, set<vector<int>>& seen) {
        if (i == (int)nums.size()) {   // base case: set me (repeats hat jaate)
            seen.insert(cur);
            return;
        }

        cur.push_back(nums[i]);   // Step 1: pick
        solve(i + 1, nums, cur, seen);
        cur.pop_back();   // undo, phir not pick
        solve(i + 1, nums, cur, seen);
    }

    vector<vector<int>> subsetsWithDup(vector<int>& nums) {
        sort(nums.begin(), nums.end());   // sort → same subset same list
        set<vector<int>> seen;
        vector<int> cur;
        solve(0, nums, cur, seen);
        return vector<vector<int>>(seen.begin(), seen.end());
    }
};
