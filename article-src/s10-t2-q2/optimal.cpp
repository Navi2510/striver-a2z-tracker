class Solution {
public:
    // subarrays with at most k distinct values
    int atMost(vector<int>& nums, int k) {
        unordered_map<int, int> freq;
        int l = 0, cnt = 0;
        for (int r = 0; r < (int)nums.size(); r++) {
            freq[nums[r]]++;
            while ((int)freq.size() > k) {
                if (--freq[nums[l]] == 0) freq.erase(nums[l]);
                l++;
            }
            cnt += r - l + 1;
        }
        return cnt;
    }
    int subarraysWithKDistinct(vector<int>& nums, int k) {
        return atMost(nums, k) - atMost(nums, k - 1);
    }
};
