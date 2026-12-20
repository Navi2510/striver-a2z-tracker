class Solution {
public:
    int subarraysWithKDistinct(vector<int>& nums, int k) {
        int n = nums.size(), cnt = 0;
        for (int i = 0; i < n; i++) {
            unordered_map<int, int> freq;
            for (int j = i; j < n; j++) {
                freq[nums[j]]++;
                if ((int)freq.size() == k) cnt++;
                else if ((int)freq.size() > k) break;
            }
        }
        return cnt;
    }
};
