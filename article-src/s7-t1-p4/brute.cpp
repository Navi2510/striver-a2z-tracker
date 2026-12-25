class Solution {
public:
    string getPermutation(int n, int k) {
        // Step 1: "123..n" ke saare permutations recursion (swap) se banao
        string s = "";
        for (int i = 1; i <= n; i++) s += char('0' + i);
        vector<string> all;
        solve(0, s, all);

        // Step 2: sort → k-th permutation index k - 1 pe
        sort(all.begin(), all.end());
        return all[k - 1];
    }

    void solve(int ind, string& s, vector<string>& all) {
        if (ind == (int)s.size()) {
            all.push_back(s);
            return;
        }
        for (int i = ind; i < (int)s.size(); i++) {
            swap(s[ind], s[i]);
            solve(ind + 1, s, all);
            swap(s[ind], s[i]);
        }
    }
};
