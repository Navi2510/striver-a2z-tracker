class Solution {
public:
    void solve(int open, int close, int n, string& cur, vector<string>& ans) {
        if ((int)cur.size() == 2 * n) {   // base case: 2n length → save
            ans.push_back(cur);
            return;
        }

        if (open < n) {   // Step 1: "(" bacha hai → lagao
            cur.push_back('(');
            solve(open + 1, close, n, cur, ans);
            cur.pop_back();
        }

        if (close < open) {   // Step 2: ")" sirf jab koi "(" khula ho
            cur.push_back(')');
            solve(open, close + 1, n, cur, ans);
            cur.pop_back();
        }
    }

    vector<string> generateParenthesis(int n) {
        vector<string> ans;
        string cur;
        solve(0, 0, n, cur, ans);   // open 0, close 0 se shuru
        return ans;
    }
};
