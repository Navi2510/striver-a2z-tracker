class Solution {
public:
    int singleNumber(vector<int>& nums) {
        unordered_map<int, int> freq;
        for (int x : nums) {
            freq[x]++;   // Step 1: har value ka count
        }

        for (auto& it : freq) {
            if (it.second == 1) return it.first;   // Step 2: count 1 wala
        }

        return -1;
    }
};
