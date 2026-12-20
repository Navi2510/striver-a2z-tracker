class Solution {
public:
    void solve(int i, int sum, vector<int>& arr, vector<int>& ans) {
        if (i == (int)arr.size()) { ans.push_back(sum); return; }   // one subset finished
        solve(i + 1, sum + arr[i], arr, ans);                  // pick arr[i]
        solve(i + 1, sum, arr, ans);                           // not pick arr[i]
    }
    vector<int> subsetSums(vector<int>& arr) {
        vector<int> ans;
        solve(0, 0, arr, ans);
        sort(ans.begin(), ans.end());
        return ans;
    }
};
