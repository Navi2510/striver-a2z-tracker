class Solution {
public:
    int findPeakElement(vector<int>& nums) {
        int n = nums.size();
        for (int i = 0; i < n; i++) {
            bool leftOk = (i == 0) || nums[i - 1] < nums[i];          // outside the array = -infinity
            bool rightOk = (i == n - 1) || nums[i] > nums[i + 1];
            if (leftOk && rightOk) return i;
        }
        return -1;
    }
};
