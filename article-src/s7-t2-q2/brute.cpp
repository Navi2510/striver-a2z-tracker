class Solution {
public:
    bool valid(const string& s) {
        int bal = 0;
        for (char c : s) {
            bal += (c == '(') ? 1 : -1;
            if (bal < 0) return false;   // )" bina "(" ke → invalid
        }

        return bal == 0;
    }

    void all(int len, string& cur, vector<string>& ans) {
        if ((int)cur.size() == len) {
            if (valid(cur)) ans.push_back(cur);   // Step 2: end me check
            return;
        }

        cur.push_back('(');   // Step 1: har position pe "(" aur ")" dono try
        all(len, cur, ans);
        cur.pop_back();
        cur.push_back(')');
        all(len, cur, ans);
        cur.pop_back();
    }

    vector<string> generateParenthesis(int n) {
        vector<string> ans;
        string cur;
        all(2 * n, cur, ans);
        return ans;
    }
};
