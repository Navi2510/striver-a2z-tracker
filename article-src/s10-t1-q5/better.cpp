class Solution {
public:
    int numSubarraysWithSum(vector<int>& nums, int goal) {
        unordered_map<int, int> seen;

        seen[0] = 1;   // Step 1: empty prefix
        int prefix = 0, cnt = 0;
        for (int x : nums) {
            prefix += x;                                                 // Step 2: prefix sum
            if (seen.count(prefix - goal)) cnt += seen[prefix - goal];   // pehle ke prefix = prefix - goal → utne subarrays

            seen[prefix]++;   // Step 3: apna prefix count
        }

        return cnt;
    }
};
