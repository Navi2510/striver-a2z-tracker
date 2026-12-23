class Solution {
public:
    vector<vector<int>> fourSum(vector<int>& nums, int target) {
        int n = nums.size();
        vector<int> a = nums;

        sort(a.begin(), a.end());   // Step 1: sort: [-2,-1,0,0,1,2]
        vector<vector<int>> ans;
        for (int i = 0; i < n; i++) {
            if (i > 0 && a[i] == a[i - 1]) continue;   // same i value → skip
            for (int j = i + 1; j < n; j++) {
                if (j > i + 1 && a[j] == a[j - 1]) continue;   // same j value → skip

                int k = j + 1, l = n - 1;   // Step 2: last do ke liye two pointers
                while (k < l) {
                    long long sum = (long long)a[i] + a[j] + a[k] + a[l];
                    if (sum < target)
                        k++;   // kam → k aage
                    else if (sum > target)
                        l--;   // zyada → l peeche
                    else {
                        ans.push_back({a[i], a[j], a[k], a[l]});   // mila → save
                        k++;
                        l--;

                        while (k < l && a[k] == a[k - 1]) k++;   // Step 3: duplicate k, l skip
                        while (k < l && a[l] == a[l + 1]) l--;
                    }
                }
            }
        }

        return ans;
    }
};
