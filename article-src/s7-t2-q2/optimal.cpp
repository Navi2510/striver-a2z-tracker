class Solution {
public:
    void solve(int open, int close, int n, string& cur, vector<string>& ans) {
        if ((int)cur.size() == 2 * n) { ans.push_back(cur); return; }
        if (open < n) {                                        // still have '(' left to use
            cur.push_back('(');
            solve(open + 1, close, n, cur, ans);
            cur.pop_back();
        }
        if (close < open) {                                    // a ')' must close an open '('
            cur.push_back(')');
            solve(open, close + 1, n, cur, ans);
            cur.pop_back();
        }
    }
    vector<string> generateParenthesis(int n) {
        vector<string> ans;
        string cur;
        solve(0, 0, n, cur, ans);
        return ans;
    }
};
