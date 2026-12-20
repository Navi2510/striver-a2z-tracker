class Solution {
public:
    vector<int> twoOddNum(vector<int>& arr) {
        unordered_map<int, int> freq;
        for (int x : arr) freq[x]++;
        vector<int> odd;
        for (auto& [val, c] : freq)
            if (c % 2 == 1) odd.push_back(val);
        return {max(odd[0], odd[1]), min(odd[0], odd[1])};     // larger first
    }
};
