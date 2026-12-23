class Solution {
public:
    int subarraySum(vector<int>& nums, int k) {
        unordered_map<int, int> freq;   // prefix sum → kitni baar aaya

        freq[0] = 1;   // Step 1: empty prefix (shuru se hi k wale piece ke liye)
        int preSum = 0, cnt = 0;
        for (int x : nums) {
            preSum += x;                                           // Step 2: prefix sum
            if (freq.count(preSum - k)) cnt += freq[preSum - k];   // pehle ke jitne prefix = preSum - k, utne pieces

            freq[preSum]++;   // Step 3: apna prefix count karo
        }

        return cnt;
    }
};
