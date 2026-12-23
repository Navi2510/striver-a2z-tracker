class Solution {
public:
    int subarraysWithKDistinct(vector<int>& nums, int k) {
        int n = nums.size(), cnt = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            unordered_map<int, int> freq;
            for (int j = i; j < n; j++) {
                freq[nums[j]]++;

                if ((int)freq.size() == k)

                    cnt++;   // Step 2: exactly k distinct → count
                else if ((int)freq.size() > k)
                    break;   // zyada → stop
            }
        }

        return cnt;
    }
};
