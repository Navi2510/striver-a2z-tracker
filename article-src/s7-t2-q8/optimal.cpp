class Solution {
public:
    void solve(int start, int target, vector<int>& c, vector<int>& cur, vector<vector<int>>& ans) {
        if (target == 0) { ans.push_back(cur); return; }
        for (int i = start; i < (int)c.size(); i++) {          // choose the NEXT element of the combo
            if (i > start && c[i] == c[i - 1]) continue;       // same value at the same position -> skip
            if (c[i] > target) break;                          // sorted: the rest are bigger
            cur.push_back(c[i]);
            solve(i + 1, target - c[i], c, cur, ans);          // each element used once
            cur.pop_back();
        }
    }
    vector<vector<int>> combinationSum2(vector<int>& candidates, int target) {
        sort(candidates.begin(), candidates.end());
        vector<vector<int>> ans;
        vector<int> cur;
        solve(0, target, candidates, cur, ans);
        return ans;
    }
};
