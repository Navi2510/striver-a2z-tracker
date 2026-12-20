class Solution {
public:
    void solve(int i, int target, vector<int>& c, vector<int>& cur, vector<vector<int>>& ans) {
        if (target == 0) { ans.push_back(cur); return; }       // exact sum reached
        if (i == (int)c.size()) return;
        if (c[i] <= target) {                                  // pick c[i] and STAY at i (reuse allowed)
            cur.push_back(c[i]);
            solve(i, target - c[i], c, cur, ans);
            cur.pop_back();
        }
        solve(i + 1, target, c, cur, ans);                     // move on to the next candidate
    }
    vector<vector<int>> combinationSum(vector<int>& candidates, int target) {
        vector<vector<int>> ans;
        vector<int> cur;
        solve(0, target, candidates, cur, ans);
        return ans;
    }
};
