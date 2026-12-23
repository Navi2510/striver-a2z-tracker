class Solution {
public:
    void solve(int start, int target, vector<int>& c, vector<int>& cur, vector<vector<int>>& ans) {
        if (target == 0) {   // base case: save
            ans.push_back(cur);
            return;
        }

        for (int i = start; i < (int)c.size(); i++) {      // Step 1: agle slot ke liye har value
            if (i > start && c[i] == c[i - 1]) continue;   // same level pe same value → skip (duplicate se bacho)
            if (c[i] > target) break;                      // sorted: baaki aur bade
            cur.push_back(c[i]);

            solve(i + 1, target - c[i], c, cur, ans);   // Step 2: lo aur aage (ek baar use)
            cur.pop_back();                             // undo
        }
    }

    vector<vector<int>> combinationSum2(vector<int>& candidates, int target) {
        sort(candidates.begin(), candidates.end());   // pehle sort
        vector<vector<int>> ans;
        vector<int> cur;
        solve(0, target, candidates, cur, ans);
        return ans;
    }
};
