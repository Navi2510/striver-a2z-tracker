class Solution {
public:
    bool isPal(const string& s, int l, int r) {
        while (l < r) if (s[l++] != s[r--]) return false;
        return true;
    }
    void solve(int start, const string& s, vector<string>& cur, vector<vector<string>>& ans) {
        if (start == (int)s.size()) { ans.push_back(cur); return; }   // whole string cut
        for (int end = start; end < (int)s.size(); end++) {    // next piece = s[start..end]
            if (isPal(s, start, end)) {                        // cut only if the piece is a palindrome
                cur.push_back(s.substr(start, end - start + 1));
                solve(end + 1, s, cur, ans);
                cur.pop_back();
            }
        }
    }
    vector<vector<string>> partition(string s) {
        vector<vector<string>> ans;
        vector<string> cur;
        solve(0, s, cur, ans);
        return ans;
    }
};
