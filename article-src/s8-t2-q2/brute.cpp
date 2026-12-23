class Solution {
public:
    int getOddOccurrence(vector<int>& arr) {
        unordered_map<int, int> freq;

        for (int x : arr) freq[x]++;   // Step 1: har value gino
        for (auto& [val, c] : freq)

            if (c % 2 == 1) return val;   // Step 2: odd count wala
        return -1;
    }
};
