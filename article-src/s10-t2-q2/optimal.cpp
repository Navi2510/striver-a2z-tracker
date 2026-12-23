class Solution {
public:
    int atMost(vector<int>& nums, int k) {
        unordered_map<int, int> freq;
        int l = 0, cnt = 0;
        for (int r = 0; r < (int)nums.size(); r++) {
            freq[nums[r]]++;   // Step 1: r add

            while ((int)freq.size() > k) {                       // Step 2: k se zyada distinct → left se hatao
                if (--freq[nums[l]] == 0) freq.erase(nums[l]);   // count 0 → value gayab
                l++;
            }

            cnt += r - l + 1;   // Step 3: r pe khatam hone wale valid
        }

        return cnt;
    }

    int subarraysWithKDistinct(vector<int>& nums, int k) {
        return atMost(nums, k) - atMost(nums, k - 1);   // exactly = atMost(k) - atMost(k-1)
    }
};
