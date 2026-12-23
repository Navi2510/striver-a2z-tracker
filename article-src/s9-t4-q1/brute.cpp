class Solution {
public:
    vector<int> maxSlidingWindow(vector<int>& nums, int k) {
        int n = nums.size();
        vector<int> ans;

        for (int i = 0; i + k <= n; i++) {   // Step 1: har window
            int mx = nums[i];

            for (int j = i; j < i + k; j++) mx = max(mx, nums[j]);   // Step 2: window scan karke max
            ans.push_back(mx);
        }

        return ans;
    }
};
