class Solution {
public:
    void solve(int num, int k, int n, vector<int>& cur, vector<vector<int>>& ans) {
        if ((int)cur.size() == k) {           // base case: k numbers chun liye
            if (n == 0) ans.push_back(cur);   // sum exact → save
            return;
        }

        for (int d = num; d <= 9 && d <= n; d++) {   // Step 1: agla digit pichhle se bada, aur bache sum se zyada nahi
            cur.push_back(d);

            solve(d + 1, k, n - d, cur, ans);   // Step 2: d lo, aage d+1 se
            cur.pop_back();                     // undo
        }
    }

    vector<vector<int>> combinationSum3(int k, int n) {
        vector<vector<int>> ans;
        vector<int> cur;
        solve(1, k, n, cur, ans);
        return ans;
    }
};
