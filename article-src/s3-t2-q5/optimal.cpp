class Solution {
public:
    vector<int> maxSubArrayElements(vector<int>& nums) {
        long long sum = 0, maxi = LLONG_MIN;

        int start = 0, ansStart = -1, ansEnd = -1;   // Step 1: current start + best ka start/end
        for (int i = 0; i < nums.size(); i++) {
            if (sum == 0) start = i;   // sum 0 → naya subarray yahan se

            sum += nums[i];     // Step 2: Kadane: add
            if (sum > maxi) {   // naya best → uski range save (3..6)
                maxi = sum;
                ansStart = start;
                ansEnd = i;
            }

            if (sum < 0) sum = 0;   // negative → chhod do
        }

        // Step 3: best range ke elements nikalo
        return vector<int>(nums.begin() + ansStart, nums.begin() + ansEnd + 1);
    }
};
