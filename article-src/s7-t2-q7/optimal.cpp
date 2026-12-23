class Solution {
public:
    void solve(int i, int target, vector<int>& c, vector<int>& cur, vector<vector<int>>& ans) {
        if (target == 0) {   // base case: exact sum → save
            ans.push_back(cur);
            return;
        }

        if (i == (int)c.size()) return;   // candidates khatam

        if (c[i] <= target) {   // Step 1: fit hota → pick aur i pe hi ruko (reuse)
            cur.push_back(c[i]);
            solve(i, target - c[i], c, cur, ans);   // same i, target kam
            cur.pop_back();                         // undo
        }

        solve(i + 1, target, c, cur, ans);   // Step 2: agle candidate pe jao
    }

    vector<vector<int>> combinationSum(vector<int>& candidates, int target) {
        vector<vector<int>> ans;
        vector<int> cur;
        solve(0, target, candidates, cur, ans);
        return ans;
    }
};
