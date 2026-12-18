class Solution {
public:
    int subarraySum(vector<int>& nums, int k) {
        unordered_map<int, int> freq;                          // prefix sum -> how many times seen
        freq[0] = 1;                                           // empty prefix
        int preSum = 0, cnt = 0;
        for (int x : nums) {
            preSum += x;
            if (freq.count(preSum - k)) cnt += freq[preSum - k];   // every earlier prefix = preSum - k
            freq[preSum]++;
        }
        return cnt;
    }
};
