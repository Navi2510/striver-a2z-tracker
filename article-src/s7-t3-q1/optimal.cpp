class Solution {
public:
    bool isPal(const string& s, int l, int r) {
        while (l < r)
            if (s[l++] != s[r--]) return false;   // palindrome check: dono ends andar
        return true;
    }

    void solve(int start, const string& s, vector<string>& cur, vector<vector<string>>& ans) {
        if (start == (int)s.size()) {   // base case: poori string kat gayi → save
            ans.push_back(cur);
            return;
        }

        for (int end = start; end < (int)s.size(); end++) {   // Step 1: agla piece s[start..end]

            if (isPal(s, start, end)) {   // Step 2: palindrome ho tabhi kaato
                cur.push_back(s.substr(start, end - start + 1));

                solve(end + 1, s, cur, ans);   // Step 3: baaki string
                cur.pop_back();                // undo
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
