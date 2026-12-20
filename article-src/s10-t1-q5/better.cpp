class Solution {
public:
    int numSubarraysWithSum(vector<int>& nums, int goal) {
        unordered_map<int, int> seen;                      // prefix sum -> how many times
        seen[0] = 1;
        int prefix = 0, cnt = 0;
        for (int x : nums) {
            prefix += x;
            if (seen.count(prefix - goal)) cnt += seen[prefix - goal];   // windows ending here
            seen[prefix]++;
        }
        return cnt;
    }
};
