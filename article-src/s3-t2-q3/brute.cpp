class Solution {
public:
    int majorityElement(vector<int>& nums) {
        int n = nums.size();

        for (int i = 0; i < n; i++) {   // Step 1: har value
            int cnt = 0;
            for (int j = 0; j < n; j++) {
                if (nums[j] == nums[i]) cnt++;   // Step 2: poore array me gino
            }

            if (cnt > n / 2) return nums[i];   // n/2 se zyada → majority
        }

        return -1;
    }
};
