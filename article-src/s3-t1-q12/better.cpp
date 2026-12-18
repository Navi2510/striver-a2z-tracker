class Solution {
public:
    int singleNumber(vector<int>& nums) {
        unordered_map<int, int> freq;
        for (int x : nums) {
            freq[x]++;                    // count every value
        }
        for (auto& it : freq) {
            if (it.second == 1) return it.first;   // the lonely one
        }
        return -1;
    }
};
