class Solution {
public:
    vector<vector<int>> fourSum(vector<int>& nums, int target) {
        int n = nums.size();
        vector<int> a = nums;
        sort(a.begin(), a.end());
        vector<vector<int>> ans;
        for (int i = 0; i < n; i++) {
            if (i > 0 && a[i] == a[i - 1]) continue;
            for (int j = i + 1; j < n; j++) {
                if (j > i + 1 && a[j] == a[j - 1]) continue;
                int k = j + 1, l = n - 1;
                while (k < l) {
                    long long sum = (long long)a[i] + a[j] + a[k] + a[l];
                    if (sum < target) k++;
                    else if (sum > target) l--;
                    else {
                        ans.push_back({a[i], a[j], a[k], a[l]});
                        k++;
                        l--;
                        while (k < l && a[k] == a[k - 1]) k++;
                        while (k < l && a[l] == a[l + 1]) l--;
                    }
                }
            }
        }
        return ans;
    }
};
