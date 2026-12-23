class Solution {
public:
    long long subArrayRanges(vector<int>& nums) {
        long long sum = 0;

        for (int i = 0; i < (int)nums.size(); i++) {   // Step 1: har start

            int mn = nums[i], mx = nums[i];   // Step 2: running min aur max
            for (int j = i; j < (int)nums.size(); j++) {
                mn = min(mn, nums[j]);
                mx = max(mx, nums[j]);
                sum += mx - mn;   // range jodo
            }
        }

        return sum;
    }
};
