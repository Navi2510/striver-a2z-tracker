class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        int n = nums.size();
        vector<int> a = nums;

        sort(a.begin(), a.end());   // Step 1: sort: [-4,-1,-1,0,1,2]
        vector<vector<int>> ans;
        for (int i = 0; i < n; i++) {
            if (i > 0 && a[i] == a[i - 1]) continue;   // same pehli value → skip

            int j = i + 1, k = n - 1;   // Step 2: baaki do ke liye two pointers
            while (j < k) {
                int sum = a[i] + a[j] + a[k];
                if (sum < 0)
                    j++;   // sum kam → bada chahiye
                else if (sum > 0)
                    k--;   // sum zyada → chhota chahiye
                else {
                    ans.push_back({a[i], a[j], a[k]});   // sum 0 → triplet save
                    j++;
                    k--;

                    while (j < k && a[j] == a[j - 1]) j++;   // Step 3: duplicate j skip
                    while (j < k && a[k] == a[k + 1]) k--;   // duplicate k skip
                }
            }
        }

        return ans;
    }
};
