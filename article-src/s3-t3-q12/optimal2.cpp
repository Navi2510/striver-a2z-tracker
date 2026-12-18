class Solution {
public:
    int maxProduct(vector<int>& nums) {
        int maxEnd = nums[0], minEnd = nums[0], ans = nums[0];
        for (int i = 1; i < nums.size(); i++) {
            int x = nums[i];
            if (x < 0) swap(maxEnd, minEnd);              // a negative swaps big and small
            maxEnd = max(x, maxEnd * x);                  // best product ending here
            minEnd = min(x, minEnd * x);                  // worst product ending here
            ans = max(ans, maxEnd);
        }
        return ans;
    }
};
