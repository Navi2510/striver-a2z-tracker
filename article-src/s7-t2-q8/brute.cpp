class Solution {
public:
    void solve(int i, int target, vector<int>& c, vector<int>& cur, set<vector<int>>& seen) {
        if (target == 0) {   // base case: set me save (duplicates hat jaate)
            seen.insert(cur);
            return;
        }

        if (i == (int)c.size() || c[i] > target) return;   // sorted: aage kuch fit nahi
        cur.push_back(c[i]);

        solve(i + 1, target - c[i], c, cur, seen);   // Step 1: pick (ek hi baar)
        cur.pop_back();

        solve(i + 1, target, c, cur, seen);   // Step 2: not pick
    }

    vector<vector<int>> combinationSum2(vector<int>& candidates, int target) {
        sort(candidates.begin(), candidates.end());   // sort → same combos same list ban jaate
        set<vector<int>> seen;
        vector<int> cur;
        solve(0, target, candidates, cur, seen);
        return vector<vector<int>>(seen.begin(), seen.end());
    }
};
