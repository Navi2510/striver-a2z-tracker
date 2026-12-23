class Solution {
public:
    vector<int> twoOddNum(vector<int>& arr) {
        unordered_map<int, int> freq;

        for (int x : arr) freq[x]++;   // Step 1: gino
        vector<int> odd;
        for (auto& [val, c] : freq)

            if (c % 2 == 1) odd.push_back(val);              // Step 2: odd count wale do
        return {max(odd[0], odd[1]), min(odd[0], odd[1])};   // bada pehle
    }
};
