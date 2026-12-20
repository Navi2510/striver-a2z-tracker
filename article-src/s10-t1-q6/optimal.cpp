class Solution {
public:
    // subarrays with at most k odd numbers (odd = 1, even = 0 -> binary sum problem)
    int atMost(vector<int>& nums, int k) {
        if (k < 0) return 0;
        int l = 0, odd = 0, cnt = 0;
        for (int r = 0; r < (int)nums.size(); r++) {
            odd += nums[r] % 2;
            while (odd > k) odd -= nums[l++] % 2;
            cnt += r - l + 1;
        }
        return cnt;
    }
    int numberOfSubarrays(vector<int>& nums, int k) {
        return atMost(nums, k) - atMost(nums, k - 1);
    }
};
