class Solution {
public:
    void solve(int n, string& cur, vector<string>& ans) {
        if ((int)cur.size() == n) { ans.push_back(cur); return; }   // string complete
        cur.push_back('0');                                    // 0 can always be placed
        solve(n, cur, ans);
        cur.pop_back();                                        // undo
        if (cur.empty() || cur.back() == '0') {                // 1 only after a 0 (or at start)
            cur.push_back('1');
            solve(n, cur, ans);
            cur.pop_back();
        }
    }
    vector<string> generateBinaryStrings(int n) {
        vector<string> ans;
        string cur;
        solve(n, cur, ans);
        return ans;
    }
};
