class Solution {
public:
    void solve(int num, int k, int n, vector<int>& cur, vector<vector<int>>& ans) {
        if ((int)cur.size() == k) {                            // picked k numbers
            if (n == 0) ans.push_back(cur);                    // and they add up exactly
            return;
        }
        for (int d = num; d <= 9 && d <= n; d++) {             // next number is bigger than the last
            cur.push_back(d);
            solve(d + 1, k, n - d, cur, ans);
            cur.pop_back();
        }
    }
    vector<vector<int>> combinationSum3(int k, int n) {
        vector<vector<int>> ans;
        vector<int> cur;
        solve(1, k, n, cur, ans);
        return ans;
    }
};
