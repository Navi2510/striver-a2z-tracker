class Solution {
public:
    vector<int> subsetSums(vector<int>& arr) {
        int n = arr.size();
        vector<int> ans;
        for (int mask = 0; mask < (1 << n); mask++) {          // each mask = one subset
            int sum = 0;
            for (int i = 0; i < n; i++) if (mask >> i & 1) sum += arr[i];
            ans.push_back(sum);
        }
        sort(ans.begin(), ans.end());
        return ans;
    }
};
