class Solution {
public:
    bool canJump(vector<int>& nums) {
        int n = nums.size();
        vector<bool> reach(n, false);   // reach[i] = i tak pahunch sakte?
        reach[0] = true;

        // Step 1: har reachable index se aage ke saare index mark karo
        for (int i = 0; i < n; i++) {
            if (!reach[i]) continue;
            for (int j = i + 1; j <= min(n - 1, i + nums[i]); j++) reach[j] = true;
        }

        // Step 2: last index mark hua?
        return reach[n - 1];
    }
};
