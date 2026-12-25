class Solution {
public:
    vector<vector<int>> subsequences(vector<int>& arr) {
        vector<vector<int>> ans;
        vector<int> ds;
        solve(0, arr, ds, ans);
        return ans;
    }

    void solve(int ind, vector<int>& arr, vector<int>& ds, vector<vector<int>>& ans) {
        // Step 1: base case → saare index decide ho gaye, ds ek subsequence hai
        if (ind == (int)arr.size()) {
            ans.push_back(ds);   // copy save (ds aage badlega)
            return;
        }

        // Step 2: PICK → arr[ind] ko ds me daalo, agle index pe jao
        ds.push_back(arr[ind]);
        solve(ind + 1, arr, ds, ans);

        // Step 3: wapas aake hatao (trial room: kapda utaaro), phir NOT PICK
        ds.pop_back();
        solve(ind + 1, arr, ds, ans);
    }
};
