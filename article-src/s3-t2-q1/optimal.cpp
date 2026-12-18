class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        int n = nums.size();
        vector<int> idx(n);                                 // sort indices by value
        for (int i = 0; i < n; i++) idx[i] = i;
        sort(idx.begin(), idx.end(), [&](int a, int b) { return nums[a] < nums[b]; });
        int left = 0, right = n - 1;
        while (left < right) {
            int sum = nums[idx[left]] + nums[idx[right]];
            if (sum == target) {
                int a = idx[left], b = idx[right];
                return {min(a, b), max(a, b)};
            } else if (sum < target) left++;                // need a bigger sum
            else right--;                                   // need a smaller sum
        }
        return {-1, -1};
    }
};
