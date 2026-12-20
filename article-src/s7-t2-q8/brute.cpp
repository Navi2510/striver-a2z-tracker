class Solution {
public:
    void solve(int i, int target, vector<int>& c, vector<int>& cur, set<vector<int>>& seen) {
        if (target == 0) { seen.insert(cur); return; }         // set removes duplicates
        if (i == (int)c.size() || c[i] > target) return;       // sorted: nothing further fits
        cur.push_back(c[i]);
        solve(i + 1, target - c[i], c, cur, seen);             // pick (each element once)
        cur.pop_back();
        solve(i + 1, target, c, cur, seen);                    // not pick
    }
    vector<vector<int>> combinationSum2(vector<int>& candidates, int target) {
        sort(candidates.begin(), candidates.end());            // equal combos become identical lists
        set<vector<int>> seen;
        vector<int> cur;
        solve(0, target, candidates, cur, seen);
        return vector<vector<int>>(seen.begin(), seen.end());
    }
};
