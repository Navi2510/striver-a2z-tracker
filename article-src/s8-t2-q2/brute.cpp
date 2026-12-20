class Solution {
public:
    int getOddOccurrence(vector<int>& arr) {
        unordered_map<int, int> freq;
        for (int x : arr) freq[x]++;
        for (auto& [val, c] : freq)
            if (c % 2 == 1) return val;
        return -1;
    }
};
