class Solution {
public:
    void solve(int n, string& cur, vector<string>& ans) {
        if ((int)cur.size() == n) {   // base case: string poori → save
            ans.push_back(cur);
            return;
        }

        cur.push_back('0');   // Step 1: 0 hamesha lag sakta
        solve(n, cur, ans);   // aage banao
        cur.pop_back();       // undo

        if (cur.empty() || cur.back() == '0') {   // Step 2: 1 sirf shuru me ya 0 ke baad
            cur.push_back('1');                   // 1 lagao, recurse, undo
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
