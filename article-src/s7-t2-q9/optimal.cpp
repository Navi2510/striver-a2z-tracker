class Solution {
public:
    void solve(int i, int sum, vector<int>& arr, vector<int>& ans) {
        if (i == (int)arr.size()) {   // base case: subset poora → sum save
            ans.push_back(sum);
            return;
        }

        solve(i + 1, sum + arr[i], arr, ans);   // Step 1: pick → sum me jodo

        solve(i + 1, sum, arr, ans);   // Step 2: not pick
    }

    vector<int> subsetSums(vector<int>& arr) {
        vector<int> ans;
        solve(0, 0, arr, ans);

        sort(ans.begin(), ans.end());   // Step 3: sort
        return ans;
    }
};
