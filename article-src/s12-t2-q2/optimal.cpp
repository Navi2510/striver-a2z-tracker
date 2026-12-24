class Solution {
public:
    bool canJump(vector<int>& nums) {
        int maxReach = 0;   // ab tak ka sabse door pahunch

        for (int i = 0; i < (int)nums.size(); i++) {
            // Step 1: i tak pahunch hi nahi sakte → fail
            if (i > maxReach) return false;

            // Step 2: i se kitna door ja sakte, update
            maxReach = max(maxReach, i + nums[i]);
        }
        return true;
    }
};
