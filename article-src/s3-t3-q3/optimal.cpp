class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        int n = nums.size();
        vector<int> a = nums;
        sort(a.begin(), a.end());
        vector<vector<int>> ans;
        for (int i = 0; i < n; i++) {
            if (i > 0 && a[i] == a[i - 1]) continue;     // same first value: skip
            int j = i + 1, k = n - 1;
            while (j < k) {
                int sum = a[i] + a[j] + a[k];
                if (sum < 0) j++;
                else if (sum > 0) k--;
                else {
                    ans.push_back({a[i], a[j], a[k]});
                    j++;
                    k--;
                    while (j < k && a[j] == a[j - 1]) j++;   // skip duplicate seconds
                    while (j < k && a[k] == a[k + 1]) k--;   // skip duplicate thirds
                }
            }
        }
        return ans;
    }
};
